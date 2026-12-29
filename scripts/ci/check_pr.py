#!/usr/bin/env python3
"""Deterministic PR guardrails for nv2n1.github.io.

Validates man-page updates/additions, manifest.jsonl integrity, internal man
links, refresh-state hygiene, and blog post rules on changed files relative to
a base git ref (default: origin/main).

Usage:
    python3 scripts/ci/check_pr.py --base origin/main
"""
import argparse
from datetime import datetime, timezone
import json
import os
import re
import subprocess
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts", "refresh-man-pages"))
import validate  # noqa: E402

MAN_MD_RE = re.compile(r"^man-src/([^/]+)/([^/]+)/([^/]+)\.md$")
POST_MD_RE = re.compile(r"^content/posts/(\d{4}-\d{2}-\d{2})-(.+)\.md$")
MAN_HREF_RE = re.compile(r'href="(/docs/linux/man/[^"#?]+)"')
STATE_FILE_RE = re.compile(r"^scripts/refresh-man-pages/refresh-state/bulk-[^/]+\.state$")
INLINE_TOC_RE = re.compile(
    r"(?im)^\s*(?:\*\*|__|\*|_)?on this page(?::(?:\*\*|__|\*|_)?|(?:\*\*|__|\*|_)?\s*:)"
)


def _git(repo, *args):
    p = subprocess.run(
        ["git", "-C", repo, *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return p.stdout


def _git_show_optional(repo, ref, path):
    p = subprocess.run(
        ["git", "-C", repo, "show", f"{ref}:{path}"],
        capture_output=True,
        text=True,
    )
    return p.stdout if p.returncode == 0 else None


def get_changed_files(repo, base_ref):
    """Return list of (status, path) tuples introduced on HEAD since base_ref.

    Uses a three-dot diff (`base_ref...HEAD`) when a merge-base is available so
    sibling PRs landing on `base_ref` do not show up as phantom changes; falls
    back to a two-dot diff for shallow clones without merge-base history.
    """
    p = subprocess.run(
        ["git", "-C", repo, "diff", "--name-status", "--no-renames",
         f"{base_ref}...HEAD"],
        capture_output=True,
        text=True,
    )
    if p.returncode == 0:
        out = p.stdout
    else:
        out = _git(repo, "diff", "--name-status", "--no-renames", base_ref, "HEAD")
    items = []
    for line in out.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t", 1)
        if len(parts) == 2:
            items.append((parts[0].strip(), parts[1].strip()))
    return items


def check_manifest_integrity(manifest_path):
    """Validate strict JSONL, unique IDs, and unique URLs across manifest.jsonl.

    Returns (errors, by_url, by_sec_name).
    """
    errors = []
    by_url = {}
    by_sec_name = {}
    seen_ids = set()

    if not os.path.isfile(manifest_path):
        return [f"missing manifest file: {manifest_path}"], by_url, by_sec_name

    with open(manifest_path, encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.strip()
            if not line:
                errors.append(f"man-src/manifest.jsonl:{lineno}: blank line")
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"man-src/manifest.jsonl:{lineno}: invalid JSON ({e})")
                continue
            if not isinstance(rec, dict):
                errors.append(f"man-src/manifest.jsonl:{lineno}: entry is not a JSON object")
                continue
            rec_id = rec.get("id")
            url = rec.get("url")
            sec = rec.get("section")
            name = rec.get("name")
            if rec_id in seen_ids:
                errors.append(f"man-src/manifest.jsonl:{lineno}: duplicate id {rec_id!r}")
            else:
                seen_ids.add(rec_id)
            if not url:
                errors.append(f"man-src/manifest.jsonl:{lineno}: missing url")
            elif url in by_url:
                errors.append(f"man-src/manifest.jsonl:{lineno}: duplicate url {url!r}")
            else:
                by_url[url] = rec
            if sec and name:
                by_sec_name[(str(sec), str(name).lower())] = rec

    return errors, by_url, by_sec_name


def check_man_pages(repo, base_ref, changed_items):
    """Run all deterministic man-page, manifest, link, and state checks."""
    errors = []
    man_md_files = [
        (st, p) for st, p in changed_items
        if st in ("A", "M") and MAN_MD_RE.match(p)
    ]
    deleted_man_files = [
        p for st, p in changed_items
        if st == "D" and MAN_MD_RE.match(p)
    ]
    manifest_touched = any(p == "man-src/manifest.jsonl" for _, p in changed_items)
    state_touched = any(
        p.startswith("scripts/refresh-man-pages/refresh-state/")
        for _, p in changed_items
    )

    if not (man_md_files or deleted_man_files or manifest_touched or state_touched):
        return errors

    manifest_path = os.path.join(repo, "man-src", "manifest.jsonl")
    m_errs, by_url, by_sec_name = check_manifest_integrity(manifest_path)
    errors.extend(m_errs)

    # Deleted man pages must not leave orphaned entries in manifest.jsonl
    for rel in deleted_man_files:
        m = MAN_MD_RE.match(rel)
        if not m:
            continue
        sec, _, name = m.groups()
        url = f"/docs/linux/man/{sec}-{name}/"
        if url in by_url or (sec, name.lower()) in by_sec_name:
            errors.append(
                f"{rel}: deleted man page still present in man-src/manifest.jsonl ({url})"
            )

    # Check newly added manifest entries point to existing .md files on disk
    if manifest_touched:
        old_manifest = _git_show_optional(repo, base_ref, "man-src/manifest.jsonl")
        old_urls = set()
        if old_manifest:
            for line in old_manifest.splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    old_urls.add(json.loads(line).get("url"))
                except json.JSONDecodeError:
                    pass
        for url, rec in by_url.items():
            if url in old_urls:
                continue
            sec = str(rec.get("section", ""))
            name = str(rec.get("name", ""))
            if not sec or not name:
                errors.append(f"man-src/manifest.jsonl: new entry missing section/name: {rec}")
                continue
            md_rel = f"man-src/{sec}/{name[0].lower()}/{name}.md"
            if not os.path.isfile(os.path.join(repo, md_rel)):
                errors.append(
                    f"man-src/manifest.jsonl: new entry {url!r} has no file on disk at {md_rel}"
                )

    # Validate each added/modified man-src .md file
    changed_specs = set()
    for st, rel in man_md_files:
        full = os.path.join(repo, rel)
        with open(full, encoding="utf-8") as f:
            new_text = f.read()
        old_text = _git_show_optional(repo, base_ref, rel) if st == "M" else None
        v_errs = validate.validate_content(new_text, existing_text=old_text)
        for code, detail in v_errs:
            errors.append(f"{rel}: [{code}] {detail}")

        try:
            fm, body = validate.parse_front_matter(new_text)
        except ValueError:
            continue

        sec = fm.get("section", "")
        name = fm.get("name", "")
        url = fm.get("url", "")
        if sec and name:
            changed_specs.add((sec, name.lower()))

        # Manifest <-> front matter consistency
        rec = by_url.get(url)
        if rec is None:
            errors.append(f"{rel}: url {url!r} missing from man-src/manifest.jsonl")
        else:
            for field in ("title", "name", "section", "url", "description"):
                if str(rec.get(field, "")) != str(fm.get(field, "")):
                    errors.append(
                        f"{rel}: manifest mismatch on {field!r}: "
                        f"manifest={rec.get(field)!r} vs page={fm.get(field)!r}"
                    )

        # Internal /docs/linux/man/... link check
        for m in MAN_HREF_RE.finditer(body):
            target = m.group(1)
            if not target.endswith("/"):
                target += "/"
            if target not in by_url:
                errors.append(f"{rel}: broken internal man link {m.group(1)!r}")

    # Refresh-state hygiene checks
    state_dir = os.path.join(repo, "scripts", "refresh-man-pages", "refresh-state")
    if os.path.isdir(state_dir):
        for fname in sorted(os.listdir(state_dir)):
            fpath = os.path.join(state_dir, fname)
            if os.path.isfile(fpath) and os.path.getsize(fpath) == 0:
                errors.append(
                    f"scripts/refresh-man-pages/refresh-state/{fname}: 0-byte file"
                )

    added_state_files = [
        p for st, p in changed_items
        if st in ("A", "M") and STATE_FILE_RE.match(p)
    ]
    if len(man_md_files) >= 5 and not added_state_files:
        errors.append(
            f"PR modifies {len(man_md_files)} man pages without adding/updating "
            f"a scripts/refresh-man-pages/refresh-state/bulk-*.state file"
        )
    if added_state_files:
        state_specs = set()
        for rel in added_state_files:
            seen_in_file = set()
            with open(os.path.join(repo, rel), encoding="utf-8") as f:
                for lineno, raw in enumerate(f, 1):
                    line = raw.strip()
                    if not line or line.startswith("#"):
                        continue
                    if ":" not in line:
                        errors.append(f"{rel}:{lineno}: malformed spec {line!r}")
                        continue
                    sec, name = line.split(":", 1)
                    # Convert raw source name (e.g. Debian::Foo, torrc) to url slug form too
                    slug = re.sub(r"[^A-Za-z0-9_-]+", "-", name).strip("-").lower()
                    key = (sec, name.lower())
                    if key in seen_in_file:
                        errors.append(f"{rel}:{lineno}: duplicate spec {line!r}")
                    seen_in_file.add(key)
                    state_specs.add(key)
                    state_specs.add((sec, slug))

        for sec, name_low in sorted(changed_specs):
            if (sec, name_low) not in state_specs:
                errors.append(
                    f"man-src/{sec}/{name_low[0]}/{name_low}.md: "
                    f"changed in PR but missing from {', '.join(added_state_files)}"
                )

    return errors


def _parse_post_date(val):
    val = val.strip().strip('"').strip("'")
    for fmt in (
        "%Y-%m-%d %H:%M:%S %z",
        "%Y-%m-%d %H:%M %z",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%dT%H:%M%z",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d",
    ):
        try:
            dt = datetime.strptime(val, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc)
        except ValueError:
            continue
    return None


def check_blog_posts(repo, changed_items, now_utc=None):
    """Validate added/modified Hugo blog posts under content/posts/."""
    errors = []
    if now_utc is None:
        now_utc = datetime.now(timezone.utc)

    for st, rel in changed_items:
        if st not in ("A", "M"):
            continue
        m = POST_MD_RE.match(rel)
        if not m:
            continue
        slug = m.group(2)
        full = os.path.join(repo, rel)
        with open(full, encoding="utf-8") as f:
            text = f.read()

        if "\u2014" in text:
            errors.append(f"{rel}: contains em dash (U+2014); use comma, colon, or hyphen")

        if INLINE_TOC_RE.search(text):
            errors.append(
                f"{rel}: contains manual 'On this page:' inline TOC; "
                "layouts/posts/single.html renders the table of contents automatically"
            )

        try:
            fm, _ = validate.parse_front_matter(text)
        except ValueError as e:
            errors.append(f"{rel}: front matter error ({e})")
            continue

        for req in ("title", "date", "url", "canonical", "categories"):
            if not fm.get(req):
                errors.append(f"{rel}: missing required front matter key {req!r}")

        date_str = fm.get("date", "")
        if date_str:
            dt = _parse_post_date(date_str)
            if dt is None:
                errors.append(f"{rel}: unparseable date {date_str!r}")
            elif dt > now_utc:
                errors.append(
                    f"{rel}: future date {date_str!r} (Hugo skips future-dated posts)"
                )

        url = fm.get("url", "")
        canonical = fm.get("canonical", "")
        expected_path = f"/{slug}/"
        if url and canonical and url != canonical:
            errors.append(f"{rel}: canonical {canonical!r} != url {url!r}")
        if url and url != expected_path:
            errors.append(f"{rel}: url {url!r} does not match filename slug {expected_path!r}")

    return errors


def main():
    ap = argparse.ArgumentParser(description="Deterministic PR guardrails.")
    ap.add_argument("--repo", default=REPO_ROOT, help="Repository root")
    ap.add_argument("--base", default="origin/main", help="Base git ref to diff against")
    args = ap.parse_args()

    changed = get_changed_files(args.repo, args.base)
    print(f"Checking {len(changed)} changed files against {args.base}...")

    errors = []
    errors.extend(check_man_pages(args.repo, args.base, changed))
    errors.extend(check_blog_posts(args.repo, changed))

    if errors:
        print(f"\nFAIL: {len(errors)} guardrail violation(s):")
        for e in errors[:50]:
            print(f"  - {e}")
        if len(errors) > 50:
            print(f"  ... and {len(errors) - 50} more")
        sys.exit(1)

    print("PASS: all deterministic PR guardrails passed.")
    sys.exit(0)


if __name__ == "__main__":
    main()
