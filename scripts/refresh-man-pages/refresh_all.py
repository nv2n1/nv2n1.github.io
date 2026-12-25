#!/usr/bin/env python3
"""Bulk man-page regeneration orchestrator for systutorials.com.

Designed to be invoked by an AI agent (opencode, agy, etc.) or a human in a
single command. Python handles all repetitive work (container setup, source
discovery, chunked parallel conversion, HTML/front-matter validation,
quarantine of failing pages, per-chunk atomic man-src/ and manifest.jsonl
updates, and checkpoint/resume), emitting only a compact summary so agents
spend tokens only on real converter edge cases.

Examples:
    # 1. One-time Docker container setup (Ubuntu 26.10 + mandoc + gnu-coreutils)
    python3 scripts/refresh-man-pages/refresh_all.py setup-container

    # 2. See how many manifest pages are available in the container
    python3 scripts/refresh-man-pages/refresh_all.py discover \\
        --stale-out /tmp/man-refresh-work/stale.txt

    # 3. Refresh all installed pages in section 1 (dry run first)
    python3 scripts/refresh-man-pages/refresh_all.py run --sections 1 --dry-run

    # 4. Refresh in resumable, PR-sized runs (at most 500 changed pages)
    python3 scripts/refresh-man-pages/refresh_all.py run \\
        --sections 1,2,3,4,5,6,7,8 --chunk-size 500 --max-changed 500 \\
        --workers 8 --state-file /tmp/man-refresh.state --resume

    # 5. Re-run only quarantined failures after fixing convert.py
    python3 scripts/refresh-man-pages/refresh_all.py run \\
        --batch-file /tmp/man-refresh-work/failures.batch
"""
import argparse
import difflib
from collections import Counter
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import convert  # noqa: E402
import validate  # noqa: E402

BASE_PACKAGES = (
    "manpages", "manpages-dev", "manpages-posix", "manpages-posix-dev",
    "man-db", "mandoc", "python3", "bash", "coreutils", "grep", "iproute2",
    "systemd", "sudo", "util-linux", "mount", "fdisk", "passwd", "findutils",
    "diffutils", "tar", "gzip", "bzip2", "xz-utils", "procps", "psmisc", "less",
)

ALL_SECTIONS = ("1", "2", "3", "4", "5", "6", "7", "8")

# Pages whose installed name is a container/platform artifact rather than a
# real upstream manual page: gnu* overlay shims (gnuls when ls is also
# installed), cross-toolchain duplicates (aarch64-linux-gnu-*), and
# version-pinned compiler pages (gcc-15, gcov-15, ...).
def is_artifact_add(sec, name, installed_by_sec, known_by_sec=None):
    installed = installed_by_sec.get(sec, set())
    known = known_by_sec.get(sec, set()) if known_by_sec else set()
    pool = {n.lower() for n in installed} | {n.lower() for n in known}
    low = name.lower()
    if low.startswith("gnu") and low != "gnu":
        return low[3:] in pool
    if "linux-gnu" in low:
        return True
    m = re.match(r"^(.+)-\d+$", low)
    if m:
        # version-pinned duplicate (gcc-15, gcov-dump-15, ...) when the
        # unpinned page is installed or already in manifest.jsonl
        return m.group(1) in pool
    m = re.match(r"^(.+?)(\d+)(?:\.\d+)+$", low)
    if m and any(c.isalpha() for c in m.group(1)):
        # dotted version-pinned duplicate (perl5.42.3, python3.14, ruby-3.3,
        # gem3.3, 2to3-3.14, g++-15.2, ...) when an unpinned page is installed
        # or already in manifest.jsonl
        prefix, major = m.group(1), m.group(2)
        candidates = {prefix + major, prefix, prefix.rstrip("-_")}
        candidates.discard("")
        if candidates & pool:
            return True
    return False


_POSIX_SUFFIX_RE = re.compile(r"\.\d+posix(?:\.gz)?$", re.IGNORECASE)
_TCL_TK_SUFFIX_RE = re.compile(r"\.\d+(?:tcl|tk)(?:\.gz)?$", re.IGNORECASE)
_NCURSES_SUFFIX_RE = re.compile(r"\.\d+(?:ncurses|x)(?:\.gz)?$", re.IGNORECASE)
_DRIFT_STOPWORDS = frozenset({
    "the", "and", "for", "from", "with", "into", "file", "files",
    "command", "commands", "line", "user", "standard", "that", "this",
    "are", "not", "one", "all", "use", "used", "using", "make", "get",
    "set", "out", "can", "has", "via", "its", "any", "new", "more",
})


def _stem_variants(tok):
    """Light suffix folding for topic-overlap checks (singular/plural/agent)."""
    out = {tok}
    if len(tok) > 5 and tok.endswith("ing"):
        out.add(tok[:-3])
        out.add(tok[:-3] + "e")
    elif len(tok) > 4 and tok.endswith("ies"):
        out.add(tok[:-3] + "y")
    elif len(tok) > 4 and tok.endswith(("ches", "shes", "sses", "xes", "zes")):
        out.add(tok[:-2])
    elif len(tok) > 4 and tok.endswith(("er", "ed")):
        out.add(tok[:-2])
        out.add(tok[:-1])
    elif len(tok) > 3 and tok.endswith("s") and not tok.endswith("ss"):
        out.add(tok[:-1])
    return out


def _desc_tokens(desc, name_parts):
    # Strip the leading "<names> – " prefix when present so shared command
    # names don't create false overlap between unrelated tools.
    parts = re.split(r"\s+[-\u2013\u2014]\s+", desc, maxsplit=1)
    summary = parts[1] if len(parts) == 2 else desc
    toks = set()
    for t in re.findall(r"[a-z]{3,}", summary.lower()):
        if t in _DRIFT_STOPWORDS or t in name_parts:
            continue
        toks.update(_stem_variants(t))
    return toks


def _is_posix_topic_drift(src, old_fm, new_fm):
    """Detect when a *posix* fallback source would overwrite an unrelated
    non-POSIX page (e.g. lwp-request GET -> POSIX SCCS get(1p), or Graphviz
    dot(1) -> POSIX shell builtin dot(1p))."""
    if not src or not _POSIX_SUFFIX_RE.search(os.path.basename(src)):
        return False
    old_desc = (old_fm.get("description") or "").strip()
    new_desc = (new_fm.get("description") or "").strip()
    if not old_desc or not new_desc:
        return False
    # Replacing the mega bash-builtins page or QuantLib/system_data_types
    # collisions with dedicated POSIX pages is intentional.
    if old_desc.startswith(("bash, :, ., [", "system_data_types", "QuantLib::")):
        return False
    name = (old_fm.get("name") or "").lower()
    name_parts = set(re.findall(r"[a-z]{3,}", name)) | ({name} if name else set())
    old_toks = _desc_tokens(old_desc, name_parts)
    new_toks = _desc_tokens(new_desc, name_parts)
    return bool(old_toks and new_toks and not (old_toks & new_toks))


def _is_tcl_tk_topic_drift(src, old_fm, new_fm):
    """Detect when a *.3tcl / *.3tk source would overwrite an unrelated
    non-Tcl/Tk page (e.g. C EOF(3) -> eof(3tcl), GNU History Library
    history(3) -> history(3tcl), Allegro font(3) -> font(3tk))."""
    if not src or not _TCL_TK_SUFFIX_RE.search(os.path.basename(src)):
        return False
    name = (old_fm.get("name") or "").lower()
    if name.startswith(("tcl_", "tk_", "ttk_")):
        return False
    old_desc = (old_fm.get("description") or "").strip()
    if re.search(r"\b(?:tcl|tk|ttk)\b", old_desc.lower()):
        return False
    return True


def _is_ncurses_topic_drift(src, old_fm, new_fm):
    """Detect when a *.3ncurses / *.3x source would overwrite an unrelated
    non-curses page (e.g. Allegro screen(3) -> SCREEN(3ncurses), Allegro
    hline(3)/vline(3)/menu(3) -> ncurses)."""
    if not src or not _NCURSES_SUFFIX_RE.search(os.path.basename(src)):
        return False
    old_desc = (old_fm.get("description") or "").strip()
    new_desc = (new_fm.get("description") or "").strip()
    if not old_desc or not new_desc:
        return False
    low_old = old_desc.lower()
    if re.search(r"\b(?:curses|ncurses|terminfo|termcap|panel|cdk)\b", low_old):
        return False
    if "allegro" in low_old or "quantlib::" in low_old:
        return True
    name = (old_fm.get("name") or "").lower()
    name_parts = set(re.findall(r"[a-z]{3,}", name)) | ({name} if name else set())
    old_toks = _desc_tokens(old_desc, name_parts)
    new_toks = _desc_tokens(new_desc, name_parts)
    return bool(old_toks and new_toks and not (old_toks & new_toks))


def _target_rel_path(sec, name):
    """Canonical lowercase '<sec>/<letter>/<url_name>.md' path matching
    convert.py's add-mode output, or None if name has no URL-safe chars."""
    uname = convert.url_name(name).lower()
    if not uname:
        return None
    return f"{sec}/{uname[0]}/{uname}.md"


def _rel_if_in_repo(path, repo_root):
    """Return repo-relative path if path resides inside repo_root, else None."""
    root_real = os.path.realpath(repo_root)
    path_real = os.path.realpath(path)
    try:
        if os.path.commonpath([root_real, path_real]) != root_real:
            return None
    except ValueError:
        return None
    return os.path.relpath(path_real, root_real)

_IMPL_SFX_ALT = "|".join(re.escape(s) for s in convert.IMPL_SUFFIXES)

# Inline scanner executed inside Docker (receives root and suffix alternation).
_SCAN_SNIPPET = r"""
import json, os, re, sys
root, sfx_alt = sys.argv[1], sys.argv[2]
out = {}
for sec in ("1", "2", "3", "4", "5", "6", "7", "8"):
    d = os.path.join(root, f"man{sec}")
    if not os.path.isdir(d):
        continue
    names = set()
    pat = re.compile(rf"^(.+?)(?:\.(?:{sfx_alt}))?\.{sec}[a-z0-9_-]*$")
    for fn in os.listdir(d):
        p = os.path.join(d, fn)
        if not os.path.isfile(p):
            continue
        base = fn[:-3] if fn.endswith(".gz") else fn
        m = pat.match(base)
        if m:
            names.add(m.group(1))
    out[sec] = sorted(names)
print(json.dumps(out))
"""


def find_repo_root(start=None):
    """Walk upward to locate the repo root containing man-src/manifest.jsonl."""
    candidates = [os.path.abspath(start)] if start else [
        os.getcwd(),
        os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..")),
    ]
    for base in candidates:
        cur = base
        while True:
            if os.path.isfile(os.path.join(cur, "man-src", "manifest.jsonl")):
                return cur
            parent = os.path.dirname(cur)
            if parent == cur:
                break
            cur = parent
    raise SystemExit("Could not locate repo root with man-src/manifest.jsonl. "
                     "Pass --repo <path>.")


def load_manifest(manifest_path):
    """Parse manifest.jsonl into (entries, max_id).

    entries maps (section, name) -> dict. Malformed legacy WP-export lines are
    skipped here and preserved byte-for-byte by sync_manifest().
    """
    entries = {}
    max_id = 0
    with open(manifest_path, encoding="utf-8") as f:
        for line in f:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            eid = e.get("id", 0)
            if isinstance(eid, int) and eid > max_id:
                max_id = eid
            sec = str(e.get("section", ""))
            name = e.get("name", "")
            if sec and name:
                entries[(sec, name)] = e
    return entries, max_id


def sync_manifest(manifest_path, desc_updates, new_entries, additions_path=None):
    """Atomically update descriptions and append new entries in manifest.jsonl.

    Description updates land in manifest.jsonl (line-disjoint between
    parallel PRs, so merges stay conflict-free). New-page entries go to
    additions_path (a per-run file) when given, so parallel PRs never
    append to the same EOF region of manifest.jsonl and never collide on
    ids. Untouched lines (including legacy malformed lines) are preserved
    byte-for-byte. Returns (updated_count, added_count).
    """
    if not desc_updates and not new_entries:
        return 0, 0

    _, max_id = load_manifest(manifest_path)
    updated = 0
    out_lines = []
    with open(manifest_path, encoding="utf-8") as f:
        for raw_line in f:
            try:
                e = json.loads(raw_line)
            except ValueError:
                out_lines.append(raw_line)
                continue
            key = (str(e.get("section", "")), e.get("name", ""))
            if key in desc_updates and e.get("description") != desc_updates[key]:
                e["description"] = desc_updates[key]
                out_lines.append(json.dumps(e, ensure_ascii=False) + "\n")
                updated += 1
            else:
                out_lines.append(raw_line)

    added = 0
    add_lines = []
    for item in new_entries:
        max_id += 1
        rec = {
            "id": max_id,
            "section": item["section"],
            "name": item["name"],
            "url": item["url"],
            "title": item["title"],
            "description": item["description"],
        }
        add_lines.append(json.dumps(rec, ensure_ascii=False) + "\n")
        added += 1
    if additions_path is not None:
        if add_lines:
            mode = "a" if os.path.isfile(additions_path) else "w"
            parent = os.path.dirname(os.path.abspath(additions_path))
            os.makedirs(parent, exist_ok=True)
            with open(additions_path, mode, encoding="utf-8") as af:
                af.writelines(add_lines)
        if updated == 0:
            return 0, added
    else:
        out_lines.extend(add_lines)

    if updated == 0 and added == 0:
        return 0, 0

    dir_name = os.path.dirname(os.path.abspath(manifest_path))
    fd, tmp_path = tempfile.mkstemp(prefix=".manifest.", dir=dir_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as out:
            out.writelines(out_lines)
        os.replace(tmp_path, manifest_path)
    except Exception:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return updated, added


def discover_installed_local(man_root):
    """Scan a local MAN_ROOT directory for available man pages by section."""
    out = {}
    for sec in ALL_SECTIONS:
        d = os.path.join(man_root, f"man{sec}")
        if not os.path.isdir(d):
            continue
        names = set()
        pat = re.compile(rf"^(.+?)(?:\.(?:{_IMPL_SFX_ALT}))?\.{sec}[a-z0-9_-]*$")
        for fn in os.listdir(d):
            p = os.path.join(d, fn)
            if not os.path.isfile(p):
                continue
            base = fn[:-3] if fn.endswith(".gz") else fn
            m = pat.match(base)
            if m:
                names.add(m.group(1))
        out[sec] = names
    return out


def discover_installed_docker(container, man_root):
    """Scan MAN_ROOT inside a running Docker container in one exec call."""
    res = subprocess.run(
        ["docker", "exec", container, "python3", "-c",
         _SCAN_SNIPPET, man_root, _IMPL_SFX_ALT],
        capture_output=True, text=True, check=True,
    )
    raw = json.loads(res.stdout)
    return {sec: set(names) for sec, names in raw.items()}


def load_batch_file(path):
    """Parse a batch file of '<sec>:<name> [update|add]' lines."""
    specs = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            spec = parts[0]
            mode = parts[1] if len(parts) > 1 else "update"
            sec, name = spec.split(":", 1)
            specs.append((sec, name, mode))
    return specs


def load_state(state_file):
    """Load completed '<sec>:<name>' specs from a checkpoint file."""
    if not state_file or not os.path.isfile(state_file):
        return set()
    done = set()
    with open(state_file, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                done.add(line)
    return done


def append_state(state_file, specs):
    """Append newly completed '<sec>:<name>' specs to the checkpoint file."""
    if not state_file or not specs:
        return
    parent = os.path.dirname(os.path.abspath(state_file))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(state_file, "a", encoding="utf-8") as f:
        for s in specs:
            f.write(s + "\n")


def build_specs(manifest_entries, installed_by_sec, sections=None,
                add_new=False, batch_file=None, completed=None,
                offset=0, limit=None, existing_targets=None):
    """Build the ordered list of (sec, name, mode) tuples to process.

    existing_targets is the set of "<sec>/<letter>/<name>" page files
    already in man-src: add-mode never touches those (registry drift pages
    stay as-is instead of colliding).
    """
    sec_filter = set(sections) if sections else None
    completed = completed or set()

    existing_lower = {p.lower() for p in (existing_targets or ())}

    if batch_file:
        specs = load_batch_file(batch_file)
        if sec_filter:
            specs = [s for s in specs if s[0] in sec_filter]
        filtered = []
        for s in specs:
            if s[2] == "add":
                rel = _target_rel_path(s[0], s[1])
                if rel is None or rel in existing_lower:
                    continue
            filtered.append(s)
        specs = filtered
    else:
        specs = []
        installed_lower = {
            sec: {n.lower() for n in names}
            for sec, names in installed_by_sec.items()
        }
        manifest_lower = {sec: set() for sec in ALL_SECTIONS}
        for (sec, name) in manifest_entries:
            manifest_lower.setdefault(sec, set()).add(name.lower())

        for (sec, name) in sorted(manifest_entries.keys()):
            if sec_filter and sec not in sec_filter:
                continue
            if name.lower() in installed_lower.get(sec, set()):
                # convert.find_source() resolves mixed-case filenames (e.g.
                # ttyS.4.gz) while keeping the repo's lowercase name canonical.
                specs.append((sec, name, "update"))

        if add_new:
            for sec in sorted(installed_by_sec.keys()):
                if sec_filter and sec not in sec_filter:
                    continue
                known_lower = manifest_lower.get(sec, set())
                seen_new = set()
                for name in sorted(installed_by_sec[sec]):
                    low = name.lower()
                    if low in known_lower or low in seen_new:
                        continue
                    if is_artifact_add(sec, name, installed_by_sec,
                                       known_by_sec=manifest_lower):
                        continue
                    rel = _target_rel_path(sec, name)
                    if rel is None or rel in existing_lower:
                        continue  # registry drift or non-URL-safe name
                    specs.append((sec, name, "add"))
                    seen_new.add(low)

    if completed:
        specs = [s for s in specs if f"{s[0]}:{s[1]}" not in completed]

    if offset:
        specs = specs[offset:]
    if limit is not None:
        specs = specs[:limit]
    return specs


def run_chunk_local(chunk_specs, chunk_dir, manifest_path, man_root, workers):
    """Run convert.py directly on the host for one chunk."""
    batch_path = os.path.join(chunk_dir, "batch.txt")
    outdir = os.path.join(chunk_dir, "out")
    if os.path.exists(outdir):
        shutil.rmtree(outdir)
    with open(batch_path, "w", encoding="utf-8") as f:
        for sec, name, mode in chunk_specs:
            suffix = f" {mode}" if mode != "update" else ""
            f.write(f"{sec}:{name}{suffix}\n")

    env = os.environ.copy()
    env["MAN_ROOT"] = man_root
    subprocess.run(
        [sys.executable, os.path.join(SCRIPT_DIR, "convert.py"),
         batch_path, outdir, manifest_path,
         "--workers", str(workers), "--quiet"],
        env=env, check=True,
    )
    return outdir


def _docker_stage_static(container, manifest_path):
    """Copy convert.py and manifest.jsonl once into the container."""
    subprocess.run(
        ["docker", "exec", container, "mkdir", "-p", "/tmp/man-refresh"],
        check=True,
    )
    subprocess.run(
        ["docker", "cp", os.path.join(SCRIPT_DIR, "convert.py"),
         f"{container}:/tmp/man-refresh/convert.py"],
        check=True,
    )
    subprocess.run(
        ["docker", "cp", manifest_path,
         f"{container}:/tmp/man-refresh/manifest.jsonl"],
        check=True,
    )


def run_chunk_docker(container, chunk_specs, chunk_dir, man_root, workers):
    """Run convert.py inside the Docker container for one chunk."""
    batch_path = os.path.join(chunk_dir, "batch.txt")
    outdir = os.path.join(chunk_dir, "out")
    if os.path.exists(outdir):
        shutil.rmtree(outdir)
    with open(batch_path, "w", encoding="utf-8") as f:
        for sec, name, mode in chunk_specs:
            suffix = f" {mode}" if mode != "update" else ""
            f.write(f"{sec}:{name}{suffix}\n")

    subprocess.run(
        ["docker", "exec", container, "bash", "-c",
         "rm -rf /tmp/man-refresh/out && mkdir -p /tmp/man-refresh/out"],
        check=True,
    )
    subprocess.run(
        ["docker", "cp", batch_path, f"{container}:/tmp/man-refresh/batch.txt"],
        check=True,
    )
    subprocess.run(
        ["docker", "exec", "-e", f"MAN_ROOT={man_root}", container,
         "python3", "/tmp/man-refresh/convert.py",
         "/tmp/man-refresh/batch.txt", "/tmp/man-refresh/out",
         "/tmp/man-refresh/manifest.jsonl",
         "--workers", str(workers), "--quiet"],
        check=True,
    )
    subprocess.run(
        ["docker", "cp", f"{container}:/tmp/man-refresh/out", outdir],
        check=True,
    )
    return outdir


def changed_line_count(old_text, new_text):
    """Number of changed lines between two page versions (unified diff
    length), used for the per-PR changed-line budget."""
    if old_text is None:
        return len(new_text.splitlines())
    if old_text == new_text:
        return 0
    diff = difflib.unified_diff(old_text.splitlines(), new_text.splitlines(),
                                lineterm="")
    return sum(1 for _ in diff)


def apply_chunk_results(rendered_dir, repo_root, dry_run=False, max_changed=None,
                        max_lines=None, max_pages=50):
    """Validate and apply one chunk's rendered pages into man-src/.

    Caps: stop at max_lines changed lines or max_pages applied pages
    (whichever comes first) so unprocessed specs remain uncheckpointed for
    the next PR/run.
    """
    report_path = os.path.join(rendered_dir, "report.jsonl")
    man_src = os.path.join(repo_root, "man-src")

    stats = {
        "converted": 0,
        "updated": 0,
        "unchanged": 0,
        "added": 0,
        "missing": 0,
        "missing_specs": [],
        "failed": 0,
        "failures": [],
        "desc_updates": {},
        "new_entries": [],
        "written_files": [],
        "completed_specs": [],
        "stopped_early": False,
        "lines_used": 0,
        "pages_applied": 0,
    }

    with open(report_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if max_changed is not None and (stats["updated"] + stats["added"]) >= max_changed:
                stats["stopped_early"] = True
                break
            if (max_lines is not None and stats["lines_used"] >= max_lines) or \
                    stats["pages_applied"] >= max_pages:
                stats["stopped_early"] = True
                break

            rec = json.loads(line)
            status = rec.get("status")
            spec = rec.get("spec", "")
            if status == "missing":
                stats["missing"] += 1
                stats["missing_specs"].append(spec)
                continue
            if status == "error":
                stats["failed"] += 1
                stats["failures"].append({
                    "spec": spec,
                    "mode": rec.get("mode", "update"),
                    "src": rec.get("src"),
                    "errors": [{
                        "code": "convert_error",
                        "detail": rec.get("error", "unknown error"),
                    }],
                })
                continue

            stats["converted"] += 1
            rel_path = rec.get("path", "")
            parts = rel_path.replace("\\", "/").split("/")
            if len(parts) < 3:
                stats["failed"] += 1
                stats["failures"].append({
                    "spec": spec,
                    "mode": status,
                    "src": rec.get("src"),
                    "errors": [{"code": "bad_path", "detail": rel_path}],
                })
                continue
            sec_dir, letter_dir, fname = parts[-3], parts[-2], parts[-1]
            local_rendered = os.path.join(rendered_dir, sec_dir, letter_dir, fname)
            target_path = os.path.join(man_src, sec_dir, letter_dir, fname)

            if status == "add" and os.path.isfile(target_path):
                stats["failed"] += 1
                stats["failures"].append({
                    "spec": spec,
                    "mode": status,
                    "src": rec.get("src"),
                    "rendered_path": local_rendered,
                    "errors": [{
                        "code": "add_collision",
                        "detail": f"refusing to overwrite existing {target_path}",
                    }],
                })
                continue

            existing_for_check = target_path if (
                status == "update" and os.path.isfile(target_path)
            ) else None
            errs = validate.validate_file(local_rendered, existing_path=existing_for_check)
            # naming-convention drift (e.g. title case) heals from the
            # existing page instead of quarantining the update
            drift_keys = set()
            real_errs = []
            for code, detail in errs:
                m = re.match(r"(\w+) changed:", detail) if code == "front_matter_drift" else None
                if m:
                    drift_keys.add(m.group(1))
                else:
                    real_errs.append((code, detail))
            if real_errs:
                stats["failed"] += 1
                stats["failures"].append({
                    "spec": spec,
                    "mode": status,
                    "src": rec.get("src"),
                    "rendered_path": local_rendered,
                    "errors": [{"code": c, "detail": d} for c, d in real_errs],
                })
                continue

            old_text = None
            old_fm = None
            if os.path.isfile(target_path):
                with open(target_path, encoding="utf-8") as of:
                    old_text = of.read()
                try:
                    old_fm, _ = validate.parse_front_matter(old_text)
                except ValueError:
                    old_fm = None

            with open(local_rendered, encoding="utf-8") as rf:
                new_text = rf.read()

            # match the existing file's front-matter style (blank line after
            # the opening ---) so style-only diffs never mark a page changed
            if old_text is not None:
                old_blank = old_text.startswith("---\n\n")
                new_blank = new_text.startswith("---\n\n")
                if old_blank and not new_blank:
                    new_text = new_text.replace("---\n", "---\n\n", 1)
                elif not old_blank and new_blank:
                    new_text = new_text.replace("---\n\n", "---\n", 1)

            if drift_keys and old_fm is not None:
                for key in drift_keys:
                    if key in old_fm:
                        new_text = re.sub(
                            rf"(?m)^{key}: .*$",
                            lambda mm, k=key, v=old_fm[key]: f"{k}: "
                            + json.dumps(v, ensure_ascii=False),
                            new_text, count=1)

            fm, _ = validate.parse_front_matter(new_text)

            if status == "update" and old_fm is not None:
                if _is_posix_topic_drift(rec.get("src"), old_fm, fm):
                    stats["failed"] += 1
                    stats["failures"].append({
                        "spec": spec,
                        "mode": status,
                        "src": rec.get("src"),
                        "rendered_path": local_rendered,
                        "errors": [{
                            "code": "posix_topic_drift",
                            "detail": (
                                f"refusing POSIX fallback overwrite: "
                                f"{old_fm.get('description', '')[:60]!r} -> "
                                f"{fm.get('description', '')[:60]!r}"
                            ),
                        }],
                    })
                    continue
                if _is_tcl_tk_topic_drift(rec.get("src"), old_fm, fm):
                    stats["failed"] += 1
                    stats["failures"].append({
                        "spec": spec,
                        "mode": status,
                        "src": rec.get("src"),
                        "rendered_path": local_rendered,
                        "errors": [{
                            "code": "tcl_tk_topic_drift",
                            "detail": (
                                f"refusing Tcl/Tk overwrite of non-Tcl/Tk page: "
                                f"{old_fm.get('description', '')[:60]!r} -> "
                                f"{fm.get('description', '')[:60]!r}"
                            ),
                        }],
                    })
                    continue
                if _is_ncurses_topic_drift(rec.get("src"), old_fm, fm):
                    stats["failed"] += 1
                    stats["failures"].append({
                        "spec": spec,
                        "mode": status,
                        "src": rec.get("src"),
                        "rendered_path": local_rendered,
                        "errors": [{
                            "code": "ncurses_topic_drift",
                            "detail": (
                                f"refusing ncurses overwrite of non-curses page: "
                                f"{old_fm.get('description', '')[:60]!r} -> "
                                f"{fm.get('description', '')[:60]!r}"
                            ),
                        }],
                    })
                    continue

            if drift_keys and old_fm is not None:
                stats["drift_healed"] = stats.get("drift_healed", 0) + len(drift_keys)

            est = changed_line_count(old_text, new_text)
            stats["lines_used"] += est
            stats["pages_applied"] += 1

            stats["completed_specs"].append(spec)
            if old_text == new_text:
                stats["unchanged"] += 1
                continue

            if not dry_run:
                os.makedirs(os.path.dirname(target_path), exist_ok=True)
                with open(target_path, "w", encoding="utf-8") as wf:
                    wf.write(new_text)
            stats["written_files"].append(target_path)

            if status == "add":
                stats["added"] += 1
                stats["new_entries"].append(fm)
            else:
                stats["updated"] += 1
                stats["desc_updates"][(fm["section"], fm["name"])] = fm["description"]

    return stats


def cmd_setup_container(args):
    """Create/start the ubuntu-man container and install man-page packages."""
    container = args.container
    inspect = subprocess.run(
        ["docker", "inspect", "-f", "{{.State.Running}}", container],
        capture_output=True, text=True,
    )
    if inspect.returncode != 0:
        print(f"Creating container {container} from {args.image}...")
        subprocess.run(
            ["docker", "run", "-d", "--name", container,
             "-e", "LC_ALL=C.UTF-8", args.image, "sleep", "infinity"],
            check=True,
        )
    elif inspect.stdout.strip() != "true":
        print(f"Starting existing container {container}...")
        subprocess.run(["docker", "start", container], check=True)
    else:
        print(f"Container {container} is already running.")

    pkgs = list(BASE_PACKAGES) + list(args.extra_packages)
    pkg_str = " ".join(pkgs)
    setup_cmd = (
        "set -e; "
        "rm -f /etc/dpkg/dpkg.cfg.d/excludes /etc/dpkg/dpkg.cfg.d/docker; "
        "export DEBIAN_FRONTEND=noninteractive; "
        "apt-get update -qq; "
        f"apt-get install -y -qq {pkg_str}; "
        "cd /tmp && rm -rf gnu gnu-coreutils_*.deb && "
        "apt-get download -qq gnu-coreutils && "
        "dpkg-deb -x gnu-coreutils_*.deb gnu && "
        "cp -a gnu/usr/share/man/. /usr/share/man/ && "
        "rm -rf gnu gnu-coreutils_*.deb"
    )
    print(f"Installing {len(pkgs)} packages + gnu-coreutils man overlay...")
    subprocess.run(["docker", "exec", container, "bash", "-c", setup_cmd], check=True)
    print(f"Container {container} is ready.")


def cmd_discover(args):
    """Report how many manifest pages are installed in MAN_ROOT by section."""
    repo_root = find_repo_root(args.repo)
    manifest_path = os.path.join(repo_root, "man-src", "manifest.jsonl")
    manifest_entries, _ = load_manifest(manifest_path)

    installed = (
        discover_installed_local(args.man_root)
        if args.local
        else discover_installed_docker(args.container, args.man_root)
    )

    by_sec = {}
    total_manifest = 0
    total_matched = 0
    total_new = 0
    stale_specs = []
    for sec in ALL_SECTIONS:
        m_names = sorted(n for (s, n) in manifest_entries if s == sec)
        i_names = installed.get(sec, set())
        i_lower = {n.lower() for n in i_names}
        m_lower = {n.lower() for n in m_names}
        matched = [n for n in m_names if n.lower() in i_lower]
        stale = [f"{sec}:{n}" for n in m_names if n.lower() not in i_lower]
        stale_specs.extend(stale)
        new_only = {n for n in i_names if n.lower() not in m_lower}
        by_sec[sec] = {
            "manifest": len(m_names),
            "installed": len(i_names),
            "refreshable": len(matched),
            "stale": len(stale),
            "new_available": len(new_only),
        }
        total_manifest += len(m_names)
        total_matched += len(matched)
        total_new += len(new_only)

    if args.stale_out:
        parent = os.path.dirname(os.path.abspath(args.stale_out))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(args.stale_out, "w", encoding="utf-8") as sf:
            for spec in stale_specs:
                sf.write(spec + "\n")

    summary = {
        "total_manifest": total_manifest,
        "total_refreshable": total_matched,
        "total_stale": len(stale_specs),
        "total_new_available": total_new,
        "sections": by_sec,
    }
    if args.stale_out:
        summary["stale_out"] = args.stale_out

    if args.json:
        print(json.dumps(summary, indent=2))
        return

    print("Section | Manifest | Installed | Refreshable |  Stale | New")
    print("--------+----------+-----------+-------------+--------+----")
    for sec in ALL_SECTIONS:
        s = by_sec[sec]
        print(f"   {sec}    | {s['manifest']:8d} | {s['installed']:9d} | "
              f"{s['refreshable']:11d} | {s['stale']:6d} | {s['new_available']:4d}")
    print("--------+----------+-----------+-------------+--------+----")
    print(f"  ALL   | {total_manifest:8d} |           | "
          f"{total_matched:11d} | {len(stale_specs):6d} | {total_new:4d}")
    if args.stale_out:
        print(f"Wrote {len(stale_specs)} unrefreshable specs -> {args.stale_out}")


def cmd_run(args):
    """Run the chunked convert -> validate -> apply -> manifest pipeline."""
    t0 = time.monotonic()
    repo_root = find_repo_root(args.repo)
    manifest_path = args.manifest or os.path.join(repo_root, "man-src", "manifest.jsonl")
    manifest_entries, _ = load_manifest(manifest_path)

    sections = (
        [s.strip() for s in args.sections.split(",") if s.strip()]
        if args.sections else None
    )
    completed = load_state(args.state_file) if args.resume else set()

    if args.batch_file:
        installed = {}
    else:
        installed = (
            discover_installed_local(args.man_root)
            if args.local
            else discover_installed_docker(args.container, args.man_root)
        )

    existing_targets = set()
    man_src_dir = os.path.join(repo_root, "man-src")
    for root, _, files in os.walk(man_src_dir):
        for fn in files:
            if fn.endswith(".md"):
                existing_targets.add(os.path.relpath(
                    os.path.join(root, fn), man_src_dir).replace(os.sep, "/"))

    specs = build_specs(
        manifest_entries,
        installed,
        sections=sections,
        add_new=args.add_new,
        batch_file=args.batch_file,
        completed=completed,
        offset=args.offset,
        limit=args.limit,
        existing_targets=existing_targets,
    )

    os.makedirs(args.workdir, exist_ok=True)
    totals = {
        "candidates": len(specs),
        "converted": 0,
        "updated": 0,
        "unchanged": 0,
        "added": 0,
        "missing": 0,
        "validation_failed": 0,
        "lines_changed": 0,
        "manifest_updated": 0,
        "manifest_added": 0,
        "dry_run": args.dry_run,
        "stopped_early": False,
    }
    all_failures = []
    all_missing_specs = []
    all_written_files = []
    all_completed_specs = []

    if specs and not args.local:
        _docker_stage_static(args.container, manifest_path)

    chunk_size = max(1, args.chunk_size)
    num_chunks = (len(specs) + chunk_size - 1) // chunk_size

    for idx in range(num_chunks):
        remaining_budget = None
        if args.max_changed is not None:
            remaining_budget = args.max_changed - (totals["updated"] + totals["added"])
            if remaining_budget <= 0:
                totals["stopped_early"] = True
                break
        remaining_lines = None
        if args.max_lines is not None:
            remaining_lines = args.max_lines - totals["lines_changed"]
            if remaining_lines <= 0:
                totals["stopped_early"] = True
                break

        chunk = specs[idx * chunk_size:(idx + 1) * chunk_size]
        chunk_dir = os.path.join(args.workdir, f"chunk_{idx:04d}")
        os.makedirs(chunk_dir, exist_ok=True)

        if args.local:
            rendered_dir = run_chunk_local(
                chunk, chunk_dir, manifest_path, args.man_root, args.workers
            )
        else:
            rendered_dir = run_chunk_docker(
                args.container, chunk, chunk_dir, args.man_root, args.workers
            )

        res = apply_chunk_results(
            rendered_dir, repo_root, dry_run=args.dry_run,
            max_changed=remaining_budget, max_lines=remaining_lines,
            max_pages=getattr(args, "max_pages", 50),
        )
        totals["converted"] += res["converted"]
        totals["updated"] += res["updated"]
        totals["unchanged"] += res["unchanged"]
        totals["added"] += res["added"]
        totals["missing"] += res["missing"]
        totals["validation_failed"] += res["failed"]
        totals["lines_changed"] += res["lines_used"]
        all_failures.extend(res["failures"])
        all_missing_specs.extend(res["missing_specs"])
        all_written_files.extend(res["written_files"])
        all_completed_specs.extend(res["completed_specs"])

        if not args.dry_run:
            # Sync manifest per chunk BEFORE checkpointing state so a crash or
            # interruption never leaves manifest.jsonl out of sync with man-src/.
            m_upd, m_add = sync_manifest(
                manifest_path, res["desc_updates"], res["new_entries"],
                additions_path=args.additions_file,
            )
            totals["manifest_updated"] += m_upd
            totals["manifest_added"] += m_add
            if args.state_file:
                append_state(args.state_file, res["completed_specs"])

        if res["stopped_early"]:
            totals["stopped_early"] = True
            break

    # Write failure artifacts so an agent can inspect/fix and re-run only failed specs.
    failures_jsonl = os.path.join(args.workdir, "failures.jsonl")
    failures_batch = os.path.join(args.workdir, "failures.batch")
    if all_failures:
        with open(failures_jsonl, "w", encoding="utf-8") as fj, \
             open(failures_batch, "w", encoding="utf-8") as fb:
            for item in all_failures:
                fj.write(json.dumps(item, ensure_ascii=False) + "\n")
                suffix = f" {item['mode']}" if item.get("mode") != "update" else ""
                fb.write(f"{item['spec']}{suffix}\n")
    else:
        for p in (failures_jsonl, failures_batch):
            if os.path.exists(p):
                os.unlink(p)

    # Write missing.batch when any requested specs were not found.
    missing_batch = os.path.join(args.workdir, "missing.batch")
    if all_missing_specs:
        with open(missing_batch, "w", encoding="utf-8") as mf:
            for spec in all_missing_specs:
                mf.write(spec + "\n")
    elif os.path.exists(missing_batch):
        os.unlink(missing_batch)

    # Write per-batch state file when requested and pages were actually changed;
    # remove any stale file at that path when 0 pages changed.
    batch_state_out = getattr(args, "batch_state_out", None)
    wrote_batch_state = False
    if not args.dry_run and batch_state_out:
        n_changed = totals["updated"] + totals["added"]
        if n_changed > 0:
            parent = os.path.dirname(os.path.abspath(batch_state_out))
            if parent:
                os.makedirs(parent, exist_ok=True)
            dedup_specs = list(dict.fromkeys(all_completed_specs))
            with open(batch_state_out, "w", encoding="utf-8") as bsf:
                bsf.write(
                    f"# {os.path.basename(batch_state_out)} - {n_changed} changed "
                    f"({totals['updated']} updated, {totals['added']} added, "
                    f"{totals['lines_changed']} lines)\n"
                )
                for spec in dedup_specs:
                    bsf.write(spec + "\n")
            wrote_batch_state = True
        elif os.path.exists(batch_state_out):
            os.unlink(batch_state_out)

    # Write changed_files.txt so an agent can easily stage/review PR slices.
    # Only include paths inside repo_root (out-of-repo --manifest/--additions-file/
    # --batch-state-out paths are excluded so git consumers never see '../...').
    changed_files_path = os.path.join(args.workdir, "changed_files.txt")
    raw_changed = list(all_written_files)
    if not args.dry_run:
        if totals["manifest_updated"] or (totals["manifest_added"] and not args.additions_file):
            raw_changed.append(manifest_path)
        if args.additions_file and totals["manifest_added"] > 0:
            raw_changed.append(args.additions_file)
        if wrote_batch_state:
            raw_changed.append(batch_state_out)
    rel_changed = []
    seen_rel = set()
    for p in raw_changed:
        rel = _rel_if_in_repo(p, repo_root)
        if rel and rel not in seen_rel:
            seen_rel.add(rel)
            rel_changed.append(rel)
    with open(changed_files_path, "w", encoding="utf-8") as cf:
        for rel in rel_changed:
            cf.write(rel + "\n")

    error_counts = Counter(
        err["code"] for item in all_failures for err in item["errors"]
    )
    totals["changed"] = totals["updated"] + totals["added"]
    totals["elapsed_s"] = round(time.monotonic() - t0, 2)
    totals["failure_codes"] = dict(error_counts)
    totals["sample_failures"] = [
        {
            "spec": item["spec"],
            "codes": [e["code"] for e in item["errors"]],
        }
        for item in all_failures[:10]
    ]
    if all_failures:
        totals["failures_jsonl"] = failures_jsonl
        totals["failures_batch"] = failures_batch
    if all_missing_specs:
        totals["missing_specs"] = all_missing_specs[:20]
        totals["missing_batch"] = missing_batch
    if totals["stopped_early"] and not args.dry_run:
        totals["note"] = ("run stopped at the line/page cap; rerun with "
                          "--resume to continue")
    totals["changed_files_txt"] = changed_files_path

    summary_path = os.path.join(args.workdir, "summary.json")
    with open(summary_path, "w", encoding="utf-8") as sf:
        json.dump(totals, sf, ensure_ascii=False, indent=2)
    totals["summary_json"] = summary_path

    if args.json:
        print(json.dumps(totals, ensure_ascii=False, indent=2))
    else:
        mode_tag = " [DRY RUN]" if args.dry_run else ""
        early_tag = " (stopped at --max-changed)" if totals["stopped_early"] else ""
        print(f"Man-page refresh complete{mode_tag}{early_tag} in {totals['elapsed_s']}s")
        print(f"  candidates={totals['candidates']} converted={totals['converted']} "
              f"updated={totals['updated']} unchanged={totals['unchanged']} "
              f"added={totals['added']} missing={totals['missing']} "
              f"failed={totals['validation_failed']}")
        if not args.dry_run:
            print(f"  manifest: {totals['manifest_updated']} descriptions updated, "
                  f"{totals['manifest_added']} entries added")
        if all_missing_specs:
            print(f"  missing: {missing_batch} ({len(all_missing_specs)} specs)")
        if all_failures:
            print(f"  failure breakdown: {dict(error_counts)}")
            print("  sample failures: " + ", ".join(
                f"{f['spec']}({','.join(f['codes'])})"
                for f in totals["sample_failures"]
            ))
            print(f"  details: {failures_jsonl}")
            print(f"  retry:   --batch-file {failures_batch}")
        print(f"  changed: {changed_files_path} ({len(rel_changed)} files)")
        print(f"  summary: {summary_path}")

    sys.exit(2 if all_failures and not args.allow_failures else 0)


def main():
    ap = argparse.ArgumentParser(
        description="Bulk man-page regeneration tool (agent-friendly, low-token output)."
    )
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_setup = sub.add_parser(
        "setup-container",
        help="Idempotently create/configure the ubuntu-man Docker container",
    )
    p_setup.add_argument("--container", default="ubuntu-man")
    p_setup.add_argument("--image", default="ubuntu:26.10")
    p_setup.add_argument("--extra-packages", nargs="*", default=[],
                         help="Additional apt packages to install")
    p_setup.set_defaults(func=cmd_setup_container)

    p_disc = sub.add_parser(
        "discover",
        help="Show how many manifest pages are available in MAN_ROOT",
    )
    p_disc.add_argument("--repo", default=None)
    p_disc.add_argument("--container", default="ubuntu-man")
    p_disc.add_argument("--local", action="store_true",
                        help="Scan local MAN_ROOT instead of Docker")
    p_disc.add_argument("--man-root", default="/usr/share/man")
    p_disc.add_argument("--stale-out", default=None,
                        help="Write manifest specs with no installed source to this file")
    p_disc.add_argument("--json", action="store_true")
    p_disc.set_defaults(func=cmd_discover)

    p_run = sub.add_parser(
        "run",
        help="Convert, validate, and apply man pages in parallel chunks",
    )
    p_run.add_argument("--repo", default=None)
    p_run.add_argument("--manifest", default=None,
                       help="Override the manifest path (defaults to <repo>/man-src/manifest.jsonl); "
                            "desc updates and known-pages lookups use this copy")
    p_run.add_argument("--container", default="ubuntu-man")
    p_run.add_argument("--local", action="store_true",
                       help="Run convert.py locally instead of inside Docker")
    p_run.add_argument("--man-root", default="/usr/share/man")
    p_run.add_argument("--sections", default=None,
                       help="Comma-separated sections (e.g. 1,2,3)")
    p_run.add_argument("--batch-file", default=None,
                       help="Explicit batch file of '<sec>:<name> [add]' lines")
    p_run.add_argument("--add-new", action="store_true",
                       help="Also add installed pages not yet in manifest.jsonl")
    p_run.add_argument("--offset", type=int, default=0)
    p_run.add_argument("--limit", type=int, default=None)
    p_run.add_argument("--max-changed", type=int, default=None,
                       help="Stop once this many pages have been updated/added (PR-size cap)")
    p_run.add_argument("--additions-file", default=None,
                       help="Write new-page manifest entries to this per-run file "
                            "instead of manifest.jsonl (keeps parallel PRs conflict-free)")
    p_run.add_argument("--max-pages", type=int, default=50,
                       help="Hard cap on applied pages per run (fallback bound "
                            "when the changed-line budget would be exceeded)")
    p_run.add_argument("--max-lines", type=int, default=None,
                       help="Stop once this many changed lines have been written (PR-size cap); "
                            "pages whose diff exceeds the whole remaining budget are skipped")
    p_run.add_argument("--chunk-size", type=int, default=500,
                       help="Pages per conversion/checkpoint chunk (default: 500)")
    p_run.add_argument("--workers", type=int, default=8,
                       help="Parallel mandoc worker processes per chunk (default: 8)")
    p_run.add_argument("--workdir", default="/tmp/man-refresh-work",
                       help="Temp directory for chunks, failures, and summary.json")
    p_run.add_argument("--state-file", default=None,
                       help="Checkpoint file of completed '<sec>:<name>' specs")
    p_run.add_argument("--batch-state-out", default=None,
                       help="Write this run's completed specs to a per-batch state file "
                            "(e.g. scripts/refresh-man-pages/refresh-state/bulk-NNN.state)")
    p_run.add_argument("--resume", action="store_true",
                       help="Skip specs already recorded in --state-file")
    p_run.add_argument("--dry-run", action="store_true",
                       help="Convert and validate without modifying man-src/ or manifest.jsonl")
    p_run.add_argument("--allow-failures", action="store_true",
                       help="Exit 0 even if some pages were quarantined for validation errors")
    p_run.add_argument("--json", action="store_true",
                       help="Emit only machine-readable JSON summary to stdout")
    p_run.set_defaults(func=cmd_run)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
