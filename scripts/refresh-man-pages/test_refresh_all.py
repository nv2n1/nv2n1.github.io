#!/usr/bin/env python3
"""Unit tests for validate.py and refresh_all.py (no Docker needed).

Run: python3 scripts/refresh-man-pages/test_refresh_all.py
"""
import json
import os
import sys
import tempfile
import unittest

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


if __name__ == "__main__":
    unittest.main()
