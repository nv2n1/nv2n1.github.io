#!/usr/bin/env python3
"""Unit tests for validate.py and refresh_all.py (no Docker needed).

Run: python3 scripts/refresh-man-pages/test_refresh_all.py
"""
import argparse
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import refresh_all  # noqa: E402
import validate  # noqa: E402


def _make_md(body, name="ls", sec="1", desc="ls \u2013 list directory contents"):
    fm = {
        "title": f"{name}({sec})",
        "name": name,
        "section": sec,
        "letter": name[0].lower(),
        "url": f"/docs/linux/man/{sec}-{name}/",
        "description": desc,
    }
    lines = ["---"] + [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items()]
    lines += ["---", "", body, ""]
    return "\n".join(lines)


class ValidateTests(unittest.TestCase):
    def test_valid_page_with_nested_dl_passes(self):
        body = (
            "<p><code>sshd_config</code> \u2013 OpenSSH daemon config</p>"
            "<h2>DESCRIPTION</h2>"
            "<dl><dt>-a</dt><dd>outer<dl><dt>-b</dt><dd>inner</dd></dl></dd></dl>"
            "<pre><code>a &lt; b &amp; c</code></pre>"
            '<p>See <a href="/docs/linux/man/8-sshd/">sshd</a>(8). &#38; ok.</p>'
        )
        self.assertEqual(validate.validate_content(_make_md(body)), [])

    def test_detects_bare_text(self):
        errs = validate.validate_content(_make_md("stray text <p>ok</p>"))
        self.assertIn("bare_text", [c for c, _ in errs])

    def test_detects_block_in_p(self):
        errs = validate.validate_content(_make_md("<p>bad <dl><dt>a</dt></dl></p>"))
        self.assertIn("block_in_p", [c for c, _ in errs])

    def test_detects_hrefless_anchor(self):
        errs = validate.validate_content(_make_md("<p><a>sshd(8)</a></p>"))
        self.assertIn("hrefless_anchor", [c for c, _ in errs])

    def test_detects_br_in_pre(self):
        errs = validate.validate_content(_make_md("<pre>a<br/>b</pre>"))
        self.assertIn("br_in_pre", [c for c, _ in errs])

    def test_detects_unbalanced_tags(self):
        errs = validate.validate_content(_make_md("<p><b>oops</p>"))
        self.assertIn("unbalanced_tags", [c for c, _ in errs])

    def test_detects_non_ascii_numeric_entity(self):
        errs = validate.validate_content(_make_md("<p>a &#8211; b</p>"))
        self.assertIn("numeric_entity", [c for c, _ in errs])

    def test_detects_leading_redundant_h2(self):
        errs = validate.validate_content(_make_md("<h2>NAME</h2><p>ls \u2013 list</p>"))
        self.assertIn("leading_redundant_h2", [c for c, _ in errs])

    def test_detects_front_matter_drift(self):
        old = _make_md("<p>old</p>", name="ls", sec="1", desc="old desc")
        new = _make_md("<p>new</p>", name="ls", sec="8", desc="new desc")
        errs = validate.validate_content(new, existing_text=old)
        self.assertIn("front_matter_drift", [c for c, _ in errs])

    def test_description_change_is_allowed(self):
        old = _make_md("<p>old</p>", name="ls", sec="1", desc="old desc")
        new = _make_md("<p>new</p>", name="ls", sec="1", desc="new desc")
        self.assertEqual(validate.validate_content(new, existing_text=old), [])


class ManifestAndDiscoveryTests(unittest.TestCase):
    def test_sync_manifest_preserves_malformed_lines_and_updates_desc(self):
        with tempfile.TemporaryDirectory() as tmp:
            mpath = os.path.join(tmp, "manifest.jsonl")
            malformed = '{"id": 2, "bad": "raw "quote""}\n'
            line1 = json.dumps({
                "id": 1, "section": "1", "name": "ls",
                "url": "/docs/linux/man/1-ls/", "title": "ls(1)",
                "description": "old desc",
            }) + "\n"
            line3 = json.dumps({
                "id": 10, "section": "8", "name": "sudo",
                "url": "/docs/linux/man/8-sudo/", "title": "sudo(8)",
                "description": "same desc",
            }) + "\n"
            with open(mpath, "w", encoding="utf-8") as f:
                f.writelines([line1, malformed, line3])

            upd, add = refresh_all.sync_manifest(
                mpath,
                desc_updates={("1", "ls"): "new desc", ("8", "sudo"): "same desc"},
                new_entries=[{
                    "section": "2", "name": "close_range",
                    "url": "/docs/linux/man/2-close_range/",
                    "title": "close_range(2)", "description": "close fds",
                }],
            )
            self.assertEqual((upd, add), (1, 1))
            with open(mpath, encoding="utf-8") as f:
                lines = f.readlines()
            self.assertEqual(len(lines), 4)
            self.assertEqual(json.loads(lines[0])["description"], "new desc")
            self.assertEqual(lines[1], malformed)  # preserved byte-for-byte
            self.assertEqual(lines[2], line3)      # unchanged line untouched
            added = json.loads(lines[3])
            self.assertEqual(added["id"], 11)
            self.assertEqual(added["name"], "close_range")

    def test_discover_and_build_specs(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "man1"))
            os.makedirs(os.path.join(tmp, "man8"))
            for p in ("man1/ls.1.gz", "man1/newcmd.1.gz", "man8/sudo.ws.8.gz"):
                open(os.path.join(tmp, p), "w").close()

            installed = refresh_all.discover_installed_local(tmp)
            self.assertEqual(installed["1"], {"ls", "newcmd"})
            self.assertEqual(installed["8"], {"sudo"})

            manifest = {("1", "ls"): {}, ("1", "missing"): {}, ("8", "sudo"): {}}
            specs = refresh_all.build_specs(manifest, installed)
            self.assertEqual(specs, [("1", "ls", "update"), ("8", "sudo", "update")])

            specs_resumed = refresh_all.build_specs(
                manifest, installed, completed={"1:ls"}
            )
            self.assertEqual(specs_resumed, [("8", "sudo", "update")])

            specs_add = refresh_all.build_specs(manifest, installed, add_new=True)
            self.assertIn(("1", "newcmd", "add"), specs_add)

    def test_mixed_case_matches_update_and_not_add(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "man4"))
            open(os.path.join(tmp, "man4", "ttyS.4.gz"), "w").close()
            installed = refresh_all.discover_installed_local(tmp)
            manifest = {("4", "ttys"): {}}
            specs = refresh_all.build_specs(manifest, installed, add_new=True)
            self.assertEqual(specs, [("4", "ttys", "update")])

    def test_discover_writes_stale_out(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            man_root = os.path.join(tmp, "man")
            os.makedirs(os.path.join(repo, "man-src"))
            os.makedirs(os.path.join(man_root, "man1"))
            open(os.path.join(man_root, "man1", "ls.1.gz"), "w").close()
            mpath = os.path.join(repo, "man-src", "manifest.jsonl")
            with open(mpath, "w", encoding="utf-8") as f:
                f.write(json.dumps({"id": 1, "section": "1", "name": "ls"}) + "\n")
                f.write(json.dumps({"id": 2, "section": "3", "name": "std_foo"}) + "\n")
            stale_out = os.path.join(tmp, "stale.txt")
            args = argparse.Namespace(
                repo=repo, container="ubuntu-man", local=True,
                man_root=man_root, stale_out=stale_out, json=True, manifest=None,
            )
            with mock.patch("builtins.print"):
                refresh_all.cmd_discover(args)
            with open(stale_out, encoding="utf-8") as f:
                self.assertEqual(f.read().splitlines(), ["3:std_foo"])


class ApplyChunkTests(unittest.TestCase):
    def test_quarantines_invalid_and_applies_valid(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            rendered = os.path.join(tmp, "rendered")
            os.makedirs(os.path.join(repo, "man-src", "1", "l"))
            os.makedirs(os.path.join(rendered, "1", "l"))
            os.makedirs(os.path.join(rendered, "1", "b"))

            good_src = os.path.join(rendered, "1", "l", "ls.md")
            bad_src = os.path.join(rendered, "1", "b", "bad.md")
            with open(good_src, "w", encoding="utf-8") as f:
                f.write(_make_md("<p>ls \u2013 list</p>", name="ls", sec="1"))
            with open(bad_src, "w", encoding="utf-8") as f:
                f.write(_make_md("bare text <p>bad</p>", name="bad", sec="1"))

            with open(os.path.join(rendered, "report.jsonl"), "w", encoding="utf-8") as f:
                f.write(json.dumps({
                    "spec": "1:ls", "status": "update", "src": "/usr/share/man/man1/ls.1.gz",
                    "description": "ls \u2013 list", "path": good_src,
                }) + "\n")
                f.write(json.dumps({
                    "spec": "1:bad", "status": "update", "src": "/usr/share/man/man1/bad.1.gz",
                    "description": "bad", "path": bad_src,
                }) + "\n")

            res = refresh_all.apply_chunk_results(rendered, repo, dry_run=False)
            self.assertEqual(res["updated"], 1)
            self.assertEqual(res["failed"], 1)
            self.assertTrue(os.path.isfile(os.path.join(repo, "man-src", "1", "l", "ls.md")))
            self.assertFalse(os.path.isfile(os.path.join(repo, "man-src", "1", "b", "bad.md")))

    def test_add_mode_refuses_to_overwrite_existing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            rendered = os.path.join(tmp, "rendered")
            os.makedirs(os.path.join(repo, "man-src", "4", "t"))
            os.makedirs(os.path.join(rendered, "4", "t"))

            existing = os.path.join(repo, "man-src", "4", "t", "ttys.md")
            with open(existing, "w", encoding="utf-8") as f:
                f.write(_make_md("<p>original</p>", name="ttys", sec="4", desc="orig"))

            new_src = os.path.join(rendered, "4", "t", "ttys.md")
            with open(new_src, "w", encoding="utf-8") as f:
                f.write(_make_md("<p>overwritten</p>", name="ttys", sec="4", desc="new"))

            with open(os.path.join(rendered, "report.jsonl"), "w", encoding="utf-8") as f:
                f.write(json.dumps({
                    "spec": "4:ttyS", "status": "add", "src": "/usr/share/man/man4/ttyS.4.gz",
                    "description": "new", "path": new_src,
                }) + "\n")

            res = refresh_all.apply_chunk_results(rendered, repo, dry_run=False)
            self.assertEqual(res["added"], 0)
            self.assertEqual(res["failed"], 1)
            self.assertEqual(res["failures"][0]["errors"][0]["code"], "add_collision")
            with open(existing, encoding="utf-8") as f:
                self.assertIn("<p>original</p>", f.read())

    def test_error_and_missing_and_max_changed(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            rendered = os.path.join(tmp, "rendered")
            os.makedirs(os.path.join(repo, "man-src", "1", "a"))
            os.makedirs(os.path.join(rendered, "1", "a"))
            os.makedirs(os.path.join(rendered, "1", "b"))

            a_src = os.path.join(rendered, "1", "a", "alpha.md")
            b_src = os.path.join(rendered, "1", "b", "beta.md")
            with open(a_src, "w", encoding="utf-8") as f:
                f.write(_make_md("<p>alpha</p>", name="alpha", sec="1"))
            with open(b_src, "w", encoding="utf-8") as f:
                f.write(_make_md("<p>beta</p>", name="beta", sec="1"))

            with open(os.path.join(rendered, "report.jsonl"), "w", encoding="utf-8") as f:
                f.write(json.dumps({"spec": "1:gone", "status": "missing"}) + "\n")
                f.write(json.dumps({
                    "spec": "1:boom", "status": "error", "mode": "update",
                    "error": "ValueError: bad",
                }) + "\n")
                f.write(json.dumps({
                    "spec": "1:alpha", "status": "update", "src": "/man1/alpha.1.gz",
                    "description": "alpha", "path": a_src,
                }) + "\n")
                f.write(json.dumps({
                    "spec": "1:beta", "status": "update", "src": "/man1/beta.1.gz",
                    "description": "beta", "path": b_src,
                }) + "\n")

            res = refresh_all.apply_chunk_results(rendered, repo, dry_run=False, max_changed=1)
            self.assertEqual(res["missing_specs"], ["1:gone"])
            self.assertEqual(res["failed"], 1)
            self.assertEqual(res["failures"][0]["errors"][0]["code"], "convert_error")
            self.assertEqual(res["updated"], 1)
            self.assertTrue(res["stopped_early"])
            self.assertEqual(res["completed_specs"], ["1:alpha"])
            self.assertFalse(os.path.isfile(os.path.join(repo, "man-src", "1", "b", "beta.md")))

    def test_per_chunk_manifest_sync_survives_midrun_crash(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            workdir = os.path.join(tmp, "work")
            state_file = os.path.join(tmp, "state.txt")
            batch_file = os.path.join(tmp, "batch.txt")
            os.makedirs(os.path.join(repo, "man-src", "1", "a"))
            os.makedirs(os.path.join(repo, "man-src", "1", "b"))

            mpath = os.path.join(repo, "man-src", "manifest.jsonl")
            with open(mpath, "w", encoding="utf-8") as f:
                f.write(json.dumps({
                    "id": 1, "section": "1", "name": "alpha",
                    "url": "/docs/linux/man/1-alpha/", "title": "alpha(1)",
                    "description": "old alpha",
                }) + "\n")
                f.write(json.dumps({
                    "id": 2, "section": "1", "name": "beta",
                    "url": "/docs/linux/man/1-beta/", "title": "beta(1)",
                    "description": "old beta",
                }) + "\n")
            with open(batch_file, "w", encoding="utf-8") as f:
                f.write("1:alpha\n1:beta\n")

            call_count = {"n": 0}

            def fake_run_chunk(chunk_specs, chunk_dir, manifest_path, man_root, workers):
                call_count["n"] += 1
                if call_count["n"] == 2:
                    raise RuntimeError("simulated mid-run crash")
                outdir = os.path.join(chunk_dir, "out")
                os.makedirs(os.path.join(outdir, "1", "a"), exist_ok=True)
                p = os.path.join(outdir, "1", "a", "alpha.md")
                with open(p, "w", encoding="utf-8") as wf:
                    wf.write(_make_md("<p>alpha</p>", name="alpha", sec="1", desc="new alpha"))
                with open(os.path.join(outdir, "report.jsonl"), "w", encoding="utf-8") as rf:
                    rf.write(json.dumps({
                        "spec": "1:alpha", "status": "update",
                        "src": "/man1/alpha.1.gz", "description": "new alpha",
                        "path": p,
                    }) + "\n")
                return outdir

            args = argparse.Namespace(
                repo=repo, container="ubuntu-man", local=True, man_root=tmp,
                sections=None, batch_file=batch_file, add_new=False,
                offset=0, limit=None, max_changed=None, max_lines=None, max_pages=50, additions_file=None, manifest=None,
                repo_root=repo, chunk_size=1,
                workers=1, workdir=workdir, state_file=state_file,
                resume=False, dry_run=False, allow_failures=False, json=True,
            )
            with mock.patch.object(refresh_all, "run_chunk_local", side_effect=fake_run_chunk):
                with self.assertRaises(RuntimeError):
                    refresh_all.cmd_run(args)

            # Chunk 1's manifest description AND checkpoint state must both be persisted!
            entries, _ = refresh_all.load_manifest(mpath)
            self.assertEqual(entries[("1", "alpha")]["description"], "new alpha")
            self.assertEqual(entries[("1", "beta")]["description"], "old beta")
            self.assertEqual(refresh_all.load_state(state_file), {"1:alpha"})


class MaxLinesBudgetTests(unittest.TestCase):
    def _make(self, rendered, sec, letter, name, body_lines):
        os.makedirs(os.path.join(rendered, sec, letter), exist_ok=True)
        path = os.path.join(rendered, sec, letter, name + ".md")
        body = "\n".join(f"<p>line {i}</p>" for i in range(body_lines))
        with open(path, "w", encoding="utf-8") as f:
            f.write(_make_md(body, name=name, sec=sec))
        return path

    def test_budget_stops_after_crossing_max_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            rendered = os.path.join(tmp, "rendered")
            for sec, letter, name, lines in (("1", "a", "small1", 30),
                                             ("1", "b", "huge", 5000),
                                             ("1", "c", "small2", 40)):
                self._make(rendered, sec, letter, name, lines)
            with open(os.path.join(rendered, "report.jsonl"), "w") as f:
                for spec, letter, name in (("1:small1", "a", "small1"),
                                           ("1:huge", "b", "huge"),
                                           ("1:small2", "c", "small2")):
                    f.write(json.dumps({"spec": spec, "status": "update",
                                        "path": os.path.join(
                                            rendered, "1", letter, name + ".md")}) + "\n")
            res = refresh_all.apply_chunk_results(rendered, repo, max_lines=100)
            self.assertEqual(res["lines_used"], 5048)  # (30+9) + (5000+9), then stops
            self.assertTrue(res["stopped_early"])
            self.assertEqual(res["completed_specs"], ["1:small1", "1:huge"])
            self.assertTrue(os.path.isfile(
                os.path.join(repo, "man-src", "1", "a", "small1.md")))
            self.assertTrue(os.path.isfile(
                os.path.join(repo, "man-src", "1", "b", "huge.md")))
            self.assertFalse(os.path.isfile(
                os.path.join(repo, "man-src", "1", "c", "small2.md")))


class SyncManifestAdditionsTests(unittest.TestCase):
    def test_additions_path_keeps_manifest_append_free(self):
        with tempfile.TemporaryDirectory() as tmp:
            mpath = os.path.join(tmp, "manifest.jsonl")
            with open(mpath, "w", encoding="utf-8") as f:
                f.write(json.dumps({"id": 1, "section": "1", "name": "alpha",
                                    "url": "/docs/linux/man/1-alpha/",
                                    "title": "alpha(1)",
                                    "description": "old"}) + "\n")
            add_path = os.path.join(tmp, "bulk-036.additions.jsonl")
            upd = {("1", "alpha"): "new alpha"}
            new_entries = [{"section": "2", "name": "f_setfl",
                            "url": "/docs/linux/man/2-f_setfl/",
                            "title": "f_setfl(2)", "description": "d"}]
            upd_n, add_n = refresh_all.sync_manifest(
                mpath, upd, new_entries, additions_path=add_path)
            self.assertEqual((upd_n, add_n), (1, 1))
            with open(mpath, encoding="utf-8") as mf:
                manifest_text = mf.read()
            with open(add_path, encoding="utf-8") as af:
                add_text = af.read()
            self.assertNotIn("f_setfl", manifest_text)
            self.assertIn("new alpha", manifest_text)
            self.assertIn("f_setfl", add_text)

    def test_empty_new_entries_does_not_create_zero_byte_additions_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            mpath = os.path.join(tmp, "manifest.jsonl")
            with open(mpath, "w", encoding="utf-8") as f:
                f.write(json.dumps({"id": 1, "section": "1", "name": "alpha",
                                    "url": "/docs/linux/man/1-alpha/",
                                    "title": "alpha(1)",
                                    "description": "old"}) + "\n")
            add_path = os.path.join(tmp, "bulk-056.additions.jsonl")
            upd_n, add_n = refresh_all.sync_manifest(
                mpath, {("1", "alpha"): "new"}, [], additions_path=add_path)
            self.assertEqual((upd_n, add_n), (1, 0))
            self.assertFalse(os.path.exists(add_path))


class RunnerGuardTests(unittest.TestCase):
    def test_validate_catches_unresolved_so_stub_variants_and_allows_prose(self):
        for body in (
            "<p>See the file man1/pdftex.1.</p>",
            "<p>See the file pdftex.1.</p>",
            "<p>See the file ../man1/pdftex.1.</p>",
            "<p>See the file man1p/foo.1p.</p>",
            "<p>See the file /usr/share/man/man1/pdftex.1.</p>",
        ):
            md = _make_md(body, name="pdflatex", sec="1")
            codes = [c for c, _ in validate.validate_content(md)]
            self.assertIn("unresolved_so", codes, f"missed: {body}")
        prose = _make_md(
            "<p>For details, See the file man1/pdftex.1 in the source tree.</p>",
            name="pdflatex", sec="1",
        )
        codes = [c for c, _ in validate.validate_content(prose)]
        self.assertNotIn("unresolved_so", codes)

    def test_validate_catches_unescaped_hugo_shortcodes(self):
        for body in (
            "<p><b>arg</b>={{<i>minutes</i>}}</p>",
            "<p>template {{% foo %}}</p>",
        ):
            md = _make_md(body, name="powercom", sec="8")
            codes = [c for c, _ in validate.validate_content(md)]
            self.assertIn("hugo_shortcode", codes, f"missed: {body}")
        escaped = _make_md(
            "<p><b>arg</b>=&#123;&#123;<i>minutes</i>}} and {{ok}}</p>",
            name="powercom", sec="8",
        )
        codes = [c for c, _ in validate.validate_content(escaped)]
        self.assertNotIn("hugo_shortcode", codes)

    def test_is_artifact_add_catches_dotted_versions_and_keeps_legit(self):
        installed = {
            "1": {"perl", "perl5.42.3", "python3", "python3.14",
                  "ruby", "ruby-3.3", "2to3", "2to3-3.14", "gcc", "gcc-15",
                  "solo3.14"},
            "7": {"smbios-type-11"},
        }
        self.assertTrue(refresh_all.is_artifact_add("1", "perl5.42.3", installed))
        self.assertTrue(refresh_all.is_artifact_add("1", "python3.14", installed))
        self.assertTrue(refresh_all.is_artifact_add("1", "ruby-3.3", installed))
        self.assertTrue(refresh_all.is_artifact_add("1", "2to3-3.14", installed))
        self.assertTrue(refresh_all.is_artifact_add("1", "gcc-15", installed))
        self.assertFalse(refresh_all.is_artifact_add("1", "solo3.14", installed))
        self.assertFalse(refresh_all.is_artifact_add("7", "smbios-type-11", installed))
        # Also catches version-pinned duplicates whose unpinned base exists in
        # manifest.jsonl even when omitted from the container (e.g. gem3.3 -> gem)
        self.assertFalse(refresh_all.is_artifact_add("1", "gem3.3", installed))
        self.assertTrue(refresh_all.is_artifact_add(
            "1", "gem3.3", installed, known_by_sec={"1": {"gem"}}))

    def test_posix_topic_drift_guards_and_negatives(self):
        # Non-POSIX-fallback page whose own name contains "posix" must pass
        self.assertFalse(refresh_all._is_posix_topic_drift(
            "/usr/share/man/man3/posix_openpt.3.gz",
            {"name": "posix_openpt", "description": "posix_openpt – open a pseudoterminal device"},
            {"name": "posix_openpt", "description": "posix_openpt – allocate pty master"},
        ))
        # Allowlisted legacy collisions (bash-builtins, QuantLib, system_data_types) pass
        self.assertFalse(refresh_all._is_posix_topic_drift(
            "/usr/share/man/man1/exec.1posix.gz",
            {"name": "exec", "description": "bash, :, ., [, alias – bash built-in commands"},
            {"name": "exec", "description": "exec – execute commands and open descriptors"},
        ))
        # Singular/plural stem folding allows legitimate same-topic POSIX updates
        self.assertFalse(refresh_all._is_posix_topic_drift(
            "/usr/share/man/man1/ctags.1posix.gz",
            {"name": "ctags", "description": "ctags – generate tag files for source code"},
            {"name": "ctags", "description": "ctags – create a tags file"},
        ))
        self.assertFalse(refresh_all._is_posix_topic_drift(
            "/usr/share/man/man1/pax.1posix.gz",
            {"name": "pax", "description": "pax – read and write file archives and copy directory hierarchies"},
            {"name": "pax", "description": "pax – portable archive interchange"},
        ))
        # Hyphenated/underscored unrelated POSIX overwrite is caught
        self.assertTrue(refresh_all._is_posix_topic_drift(
            "/usr/share/man/man1/foo_bar.1posix.gz",
            {"name": "foo_bar", "description": "foo_bar – draw directed graphs"},
            {"name": "foo_bar", "description": "foo_bar – compile sccs deltas"},
        ))

    def test_ncurses_topic_drift_guards_and_negatives(self):
        self.assertTrue(refresh_all._is_ncurses_topic_drift(
            "/usr/share/man/man3/SCREEN.3ncurses.gz",
            {"name": "screen", "description": "screen – Global pointer to the screen hardware video memory. Allegro"},
            {"name": "screen", "description": "bool, chtype, SCREEN, WINDOW – curses data types"},
        ))
        self.assertFalse(refresh_all._is_ncurses_topic_drift(
            "/usr/share/man/man3/curs_border.3x.gz",
            {"name": "wborder", "description": "wborder – create curses borders"},
            {"name": "wborder", "description": "border, wborder – create curses borders"},
        ))

    def test_tcl_tk_topic_drift_guards_and_negatives(self):
        # Non-Tcl/Tk pages overwritten by *.3tcl / *.3tk are caught
        self.assertTrue(refresh_all._is_tcl_tk_topic_drift(
            "/usr/share/man/man3/eof.3tcl.gz",
            {"name": "eof", "description": "EOF – end of file or error indicator"},
            {"name": "eof", "description": "eof – Check for end of file condition on channel"},
        ))
        self.assertTrue(refresh_all._is_tcl_tk_topic_drift(
            "/usr/share/man/man3/history.3tcl.gz",
            {"name": "history", "description": "history – GNU History Library"},
            {"name": "history", "description": "history – Manipulate the history list"},
        ))
        self.assertTrue(refresh_all._is_tcl_tk_topic_drift(
            "/usr/share/man/man3/font.3tk.gz",
            {"name": "font", "description": "font – A simple 8x8 fixed size font. Allegro"},
            {"name": "font", "description": "font – Create and inspect fonts."},
        ))
        # Genuine Tcl/Tk pages pass (by prefix or existing Tcl/Tk description)
        self.assertFalse(refresh_all._is_tcl_tk_topic_drift(
            "/usr/share/man/man3/Tcl_Alloc.3tcl.gz",
            {"name": "tcl_alloc", "description": "Tcl_Alloc – allocate or free heap memory"},
            {"name": "tcl_alloc", "description": "Tcl_Alloc – allocate or free heap memory"},
        ))
        self.assertFalse(refresh_all._is_tcl_tk_topic_drift(
            "/usr/share/man/man3/Tk_CreateWindow.3tk.gz",
            {"name": "tk_createwindow", "description": "Tk_CreateWindow – create or delete window"},
            {"name": "tk_createwindow", "description": "Tk_CreateWindow – create or delete window"},
        ))
        self.assertFalse(refresh_all._is_tcl_tk_topic_drift(
            "/usr/share/man/man3/canvas.3tk.gz",
            {"name": "canvas", "description": "canvas – Create and manipulate Tk canvas widgets"},
            {"name": "canvas", "description": "canvas – Create and manipulate canvas widgets"},
        ))
        # Non-.3tcl/.3tk sources are never flagged
        self.assertFalse(refresh_all._is_tcl_tk_topic_drift(
            "/usr/share/man/man3/EVP_MD_fetch.3ssl.gz",
            {"name": "evp_md_fetch", "description": "EVP_MD_fetch – message digest"},
            {"name": "evp_md_fetch", "description": "EVP_MD_fetch – message digest"},
        ))

    def test_posix_topic_drift_quarantines_without_inflating_drift_healed(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            existing = os.path.join(repo, "man-src", "1", "g", "get.md")
            os.makedirs(os.path.dirname(existing), exist_ok=True)
            with open(existing, "w", encoding="utf-8") as f:
                f.write(_make_md(
                    "<p>lwp-request, GET, POST, HEAD – Simple command line user agent</p>",
                    name="get", sec="1",
                    desc="lwp-request, GET, POST, HEAD – Simple command line user agent",
                ))
            rendered = os.path.join(tmp, "rendered")
            rpath = os.path.join(rendered, "1", "g", "get.md")
            os.makedirs(os.path.dirname(rpath), exist_ok=True)
            with open(rpath, "w", encoding="utf-8") as f:
                f.write(_make_md(
                    "<p>get – get a version of an SCCS file (DEVELOPMENT)</p>",
                    name="get", sec="1",
                    desc="get – get a version of an SCCS file (DEVELOPMENT)",
                ).replace('title: "get(1)"', 'title: "GET(1)"'))
            with open(os.path.join(rendered, "report.jsonl"), "w", encoding="utf-8") as f:
                f.write(json.dumps({
                    "spec": "1:get", "status": "update",
                    "src": "/usr/share/man/man1/get.1posix.gz",
                    "path": rpath,
                }) + "\n")
            res = refresh_all.apply_chunk_results(rendered, repo)
            self.assertEqual(res["updated"], 0)
            self.assertEqual(res["failed"], 1)
            self.assertEqual(res.get("drift_healed", 0), 0)
            self.assertEqual(res["failures"][0]["errors"][0]["code"], "posix_topic_drift")

    def test_build_specs_batch_file_existing_targets_url_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            batch = os.path.join(tmp, "batch.txt")
            with open(batch, "w", encoding="utf-8") as f:
                f.write(
                    "5:systemd.unit add\n"
                    "8:mkfs.ext4 add\n"
                    "3:File::Find add\n"
                    "4:ttyS add\n"
                    "1:[ add\n"
                    "5:systemd.unit update\n"
                    "1:brand_new add\n"
                )
            existing = {
                "5/s/systemd-unit.md",
                "8/m/mkfs-ext4.md",
                "3/f/file-find.md",
                "4/t/ttys.md",
            }
            specs = refresh_all.build_specs(
                {}, {}, batch_file=batch, existing_targets=existing,
            )
            self.assertEqual(
                specs,
                [("5", "systemd.unit", "update"), ("1", "brand_new", "add")],
            )

    def test_batch_state_out_changed_summary_and_out_of_repo_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            os.makedirs(os.path.join(repo, "man-src", "1", "a"), exist_ok=True)
            mpath = os.path.join(repo, "man-src", "manifest.jsonl")
            with open(mpath, "w", encoding="utf-8") as f:
                f.write(json.dumps({
                    "id": 1, "section": "1", "name": "alpha",
                    "url": "/docs/linux/man/1-alpha/",
                    "title": "alpha(1)", "description": "alpha – old",
                }) + "\n")
            with open(os.path.join(repo, "man-src", "1", "a", "alpha.md"), "w") as f:
                f.write(_make_md("<p>old</p>", name="alpha", sec="1", desc="alpha – old"))
            batch_file = os.path.join(tmp, "batch.txt")
            with open(batch_file, "w") as f:
                f.write("1:alpha\n2:newpage add\n")
            workdir = os.path.join(tmp, "work")
            batch_state = os.path.join(repo, "scripts", "refresh-man-pages",
                                       "refresh-state", "bulk-099.state")
            add_path = os.path.join(repo, "scripts", "refresh-man-pages",
                                    "refresh-state", "bulk-099.additions.jsonl")
            out_of_repo_manifest = os.path.join(tmp, "external-manifest.jsonl")
            shutil.copyfile(mpath, out_of_repo_manifest)

            def fake_run_chunk(chunk, chunk_dir, manifest_path, man_root, workers):
                out = os.path.join(chunk_dir, "out")
                p1 = os.path.join(out, "1", "a", "alpha.md")
                p2 = os.path.join(out, "2", "n", "newpage.md")
                os.makedirs(os.path.dirname(p1), exist_ok=True)
                os.makedirs(os.path.dirname(p2), exist_ok=True)
                with open(p1, "w", encoding="utf-8") as f:
                    f.write(_make_md("<p>old</p>", name="alpha", sec="1", desc="alpha – old"))
                with open(p2, "w", encoding="utf-8") as f:
                    f.write(_make_md("<p>brand new</p>", name="newpage", sec="2", desc="newpage – d"))
                with open(os.path.join(out, "report.jsonl"), "w") as f:
                    for sec, name, mode in chunk:
                        p = p1 if name == "alpha" else p2
                        f.write(json.dumps({"spec": f"{sec}:{name}", "status": mode, "path": p}) + "\n")
                return out

            # 1) dry_run=True must not write batch_state_out or additions_file
            dry_args = argparse.Namespace(
                repo=repo, container="ubuntu-man", local=True, man_root=tmp,
                sections=None, batch_file=batch_file, add_new=False,
                offset=0, limit=None, max_changed=None, max_lines=None, max_pages=50,
                additions_file=add_path, manifest=out_of_repo_manifest, chunk_size=10,
                workers=1, workdir=workdir, state_file=None,
                batch_state_out=batch_state, resume=False, dry_run=True,
                allow_failures=False, json=True,
            )
            with mock.patch.object(refresh_all, "run_chunk_local", side_effect=fake_run_chunk), \
                 mock.patch("builtins.print"), \
                 self.assertRaises(SystemExit) as cm:
                refresh_all.cmd_run(dry_args)
            self.assertEqual(cm.exception.code, 0)
            self.assertFalse(os.path.exists(batch_state))
            self.assertFalse(os.path.exists(add_path))

            # 2) real run: manifest_added=1, manifest_updated=0, out-of-repo manifest excluded
            dry_args.dry_run = False
            with mock.patch.object(refresh_all, "run_chunk_local", side_effect=fake_run_chunk), \
                 mock.patch("builtins.print"), \
                 self.assertRaises(SystemExit) as cm:
                refresh_all.cmd_run(dry_args)
            self.assertEqual(cm.exception.code, 0)
            self.assertTrue(os.path.isfile(batch_state))
            self.assertTrue(os.path.isfile(add_path))
            with open(os.path.join(workdir, "summary.json"), encoding="utf-8") as f:
                summary = json.load(f)
            self.assertEqual(summary["changed"], 1)
            with open(os.path.join(workdir, "changed_files.txt"), encoding="utf-8") as f:
                changed_files = [l.strip() for l in f if l.strip()]
            self.assertIn("scripts/refresh-man-pages/refresh-state/bulk-099.state", changed_files)
            self.assertIn("scripts/refresh-man-pages/refresh-state/bulk-099.additions.jsonl", changed_files)
            self.assertFalse(any(p.startswith("..") for p in changed_files))
            self.assertNotIn("man-src/manifest.jsonl", changed_files)

            # 3) 0-changed run unlinks any stale batch_state_out and omits it
            batch_unchanged = os.path.join(tmp, "batch_unchanged.txt")
            with open(batch_unchanged, "w") as f:
                f.write("1:alpha\n")
            dry_args.batch_file = batch_unchanged
            with mock.patch.object(refresh_all, "run_chunk_local", side_effect=fake_run_chunk), \
                 mock.patch("builtins.print"), \
                 self.assertRaises(SystemExit) as cm:
                refresh_all.cmd_run(dry_args)
            self.assertEqual(cm.exception.code, 0)
            self.assertFalse(os.path.exists(batch_state))
            with open(os.path.join(workdir, "changed_files.txt"), encoding="utf-8") as f:
                self.assertEqual(f.read().strip(), "")


if __name__ == "__main__":
    unittest.main()
