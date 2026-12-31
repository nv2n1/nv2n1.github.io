#!/usr/bin/env python3
"""Unit tests for scripts/ci/check_pr.py."""
from datetime import datetime, timezone
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_pr  # noqa: E402


def _git(repo, *args):
    subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True, text=True)


def _write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def _make_man_md(name="foo", sec="1", desc="foo \u2013 demo tool", body="<p>foo \u2013 demo tool</p>\n<p>Body text.</p>\n"):
    return (
        "---\n"
        f'title: "{name}({sec})"\n'
        f'name: "{name}"\n'
        f'section: "{sec}"\n'
        f'letter: "{name[0].lower()}"\n'
        f'url: "/docs/linux/man/{sec}-{name}/"\n'
        f'description: "{desc}"\n'
        "---\n\n"
        f"{body}"
    )


def _init_repo(tmp):
    _git(tmp, "init", "-b", "main")
    _git(tmp, "config", "user.email", "test@example.com")
    _git(tmp, "config", "user.name", "Test")
    rec = {
        "id": 1,
        "section": "1",
        "name": "foo",
        "url": "/docs/linux/man/1-foo/",
        "title": "foo(1)",
        "description": "foo \u2013 demo tool",
    }
    _write(os.path.join(tmp, "man-src/manifest.jsonl"), json.dumps(rec, ensure_ascii=False) + "\n")
    _write(os.path.join(tmp, "man-src/1/f/foo.md"), _make_man_md())
    _git(tmp, "add", "-A")
    _git(tmp, "commit", "-m", "init")


class CheckPrManTests(unittest.TestCase):
    def test_valid_man_update_and_state_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            _init_repo(tmp)
            _write(
                os.path.join(tmp, "man-src/1/f/foo.md"),
                _make_man_md(body='<p>foo \u2013 demo tool</p>\n<p>See <a href="/docs/linux/man/1-foo/">foo</a>(1).</p>\n'),
            )
            _write(
                os.path.join(tmp, "scripts/refresh-man-pages/refresh-state/bulk-001.state"),
                "# bulk-001.state - 1 changed\n1:foo\n",
            )
            _git(tmp, "add", "-A")
            _git(tmp, "commit", "-m", "update foo")
            changed = check_pr.get_changed_files(tmp, "HEAD~1")
            self.assertEqual(check_pr.check_man_pages(tmp, "HEAD~1", changed), [])

    def test_catches_hugo_shortcode_and_broken_link_and_manifest_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            _init_repo(tmp)
            _write(
                os.path.join(tmp, "man-src/1/f/foo.md"),
                _make_man_md(
                    desc="foo \u2013 changed desc",
                    body='<p>arg={{<i>bad</i>}} see <a href="/docs/linux/man/1-nope/">nope</a>(1)</p>\n',
                ),
            )
            _git(tmp, "add", "-A")
            _git(tmp, "commit", "-m", "broken update")
            changed = check_pr.get_changed_files(tmp, "HEAD~1")
            errs = check_pr.check_man_pages(tmp, "HEAD~1", changed)
            joined = "\n".join(errs)
            self.assertIn("hugo_shortcode", joined)
            self.assertIn("broken internal man link", joined)
            self.assertIn("manifest mismatch on 'description'", joined)

    def test_catches_malformed_manifest_and_duplicate_id_and_missing_disk_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            _init_repo(tmp)
            mpath = os.path.join(tmp, "man-src/manifest.jsonl")
            with open(mpath, "a", encoding="utf-8") as f:
                f.write('{"id": 1, "section": "1", "name": "dup", "url": "/docs/linux/man/1-dup/", "title": "dup(1)", "description": "d"}\n')
                f.write('{"id": 2, "section": "1", "name": "bad", "description": "unescaped "quote""}\n')
            _git(tmp, "add", "-A")
            _git(tmp, "commit", "-m", "bad manifest")
            changed = check_pr.get_changed_files(tmp, "HEAD~1")
            errs = check_pr.check_man_pages(tmp, "HEAD~1", changed)
            joined = "\n".join(errs)
            self.assertIn("duplicate id 1", joined)
            self.assertIn("invalid JSON", joined)
            self.assertIn("no file on disk", joined)

    def test_catches_zero_byte_state_and_missing_spec_in_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            _init_repo(tmp)
            _write(os.path.join(tmp, "man-src/1/f/foo.md"), _make_man_md(body="<p>Updated body.</p>\n"))
            _write(os.path.join(tmp, "scripts/refresh-man-pages/refresh-state/bulk-002.additions.jsonl"), "")
            _write(os.path.join(tmp, "scripts/refresh-man-pages/refresh-state/bulk-002.state"), "# empty\n")
            _git(tmp, "add", "-A")
            _git(tmp, "commit", "-m", "bad state")
            changed = check_pr.get_changed_files(tmp, "HEAD~1")
            errs = check_pr.check_man_pages(tmp, "HEAD~1", changed)
            joined = "\n".join(errs)
            self.assertIn("0-byte file", joined)
            self.assertIn("missing from scripts/refresh-man-pages/refresh-state/bulk-002.state", joined)

    def test_catches_deleted_man_page_with_orphaned_manifest_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            _init_repo(tmp)
            os.remove(os.path.join(tmp, "man-src/1/f/foo.md"))
            _git(tmp, "add", "-A")
            _git(tmp, "commit", "-m", "delete foo without updating manifest")
            changed = check_pr.get_changed_files(tmp, "HEAD~1")
            errs = check_pr.check_man_pages(tmp, "HEAD~1", changed)
            self.assertTrue(any("deleted man page still present" in e for e in errs), errs)

    def test_catches_bulk_pr_missing_state_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            _init_repo(tmp)
            mpath = os.path.join(tmp, "man-src/manifest.jsonl")
            with open(mpath, "a", encoding="utf-8") as f:
                for idx in range(2, 7):
                    name = f"tool{idx}"
                    rec = {
                        "id": idx, "section": "1", "name": name,
                        "url": f"/docs/linux/man/1-{name}/",
                        "title": f"{name}(1)", "description": f"{name} \u2013 demo",
                    }
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    _write(os.path.join(tmp, f"man-src/1/t/{name}.md"), _make_man_md(name=name, desc=f"{name} \u2013 demo"))
            _git(tmp, "add", "-A")
            _git(tmp, "commit", "-m", "bulk add 5 pages without state file")
            changed = check_pr.get_changed_files(tmp, "HEAD~1")
            errs = check_pr.check_man_pages(tmp, "HEAD~1", changed)
            self.assertTrue(any("without adding/updating" in e for e in errs), errs)


class CheckPrBlogTests(unittest.TestCase):
    def test_valid_post_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            rel = "content/posts/2026-12-20-my-post.md"
            _write(
                os.path.join(tmp, rel),
                '---\ntitle: "My Post"\ndate: 2026-12-20 00:30:00 +0000\n'
                'categories: [linux]\ncanonical: /my-post/\nurl: /my-post/\n---\n\nHello world.\n',
            )
            now = datetime(2026, 12, 25, 0, 0, tzinfo=timezone.utc)
            self.assertEqual(check_pr.check_blog_posts(tmp, [("A", rel)], now_utc=now), [])

    def test_minute_precision_post_date_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            rel = "content/posts/2026-12-20-min-date.md"
            _write(
                os.path.join(tmp, rel),
                '---\ntitle: "Min Date"\ndate: 2026-12-20 00:30 +0000\n'
                'categories: [linux]\ncanonical: /min-date/\nurl: /min-date/\n---\n\nHello.\n',
            )
            now = datetime(2026, 12, 25, 0, 0, tzinfo=timezone.utc)
            self.assertEqual(check_pr.check_blog_posts(tmp, [("A", rel)], now_utc=now), [])

    def test_catches_future_date_url_mismatch_and_em_dash(self):
        with tempfile.TemporaryDirectory() as tmp:
            rel = "content/posts/2026-12-26-my-post.md"
            _write(
                os.path.join(tmp, rel),
                '---\ntitle: "My Post"\ndate: 2026-12-26 00:30:00 +0000\n'
                'categories: [linux]\ncanonical: /other/\nurl: /wrong/\n---\n\nHello \u2014 world.\n',
            )
            now = datetime(2026, 12, 25, 0, 0, tzinfo=timezone.utc)
            errs = check_pr.check_blog_posts(tmp, [("A", rel)], now_utc=now)
            joined = "\n".join(errs)
            self.assertIn("future date", joined)
            self.assertIn("canonical", joined)
            self.assertIn("does not match filename slug", joined)
            self.assertIn("em dash", joined)

    def test_catches_inline_on_this_page_toc_but_allows_prose(self):
        with tempfile.TemporaryDirectory() as tmp:
            now = datetime(2026, 12, 25, 0, 0, tzinfo=timezone.utc)
            header = (
                '---\ntitle: "TOC Test"\ndate: 2026-12-20 00:30:00 +0000\n'
                'categories: [linux]\ncanonical: /toc-test/\nurl: /toc-test/\n---\n\n'
            )
            for idx, body in enumerate([
                "**On this page:** [A](#a) · [B](#b)\n",
                "On this page: [A](#a)\n",
            ]):
                rel = "content/posts/2026-12-20-toc-test.md"
                _write(os.path.join(tmp, rel), header + body)
                errs = check_pr.check_blog_posts(tmp, [("A", rel)], now_utc=now)
                self.assertTrue(
                    any("On this page:" in e for e in errs),
                    f"case {idx}: expected inline TOC error, got {errs}",
                )

            rel = "content/posts/2026-12-20-toc-test.md"
            _write(os.path.join(tmp, rel), header + "You can view recent queries on this page.\n")
            self.assertEqual(check_pr.check_blog_posts(tmp, [("A", rel)], now_utc=now), [])

    def test_three_dot_diff_ignores_diverged_main_commits(self):
        with tempfile.TemporaryDirectory() as tmp:
            _init_repo(tmp)
            _git(tmp, "checkout", "-b", "feature")
            _write(os.path.join(tmp, "man-src/1/f/foo.md"), _make_man_md(body="<p>foo \u2013 demo tool</p>\n<p>Updated.</p>\n"))
            _git(tmp, "add", "-A")
            _git(tmp, "commit", "-m", "feature change")
            _git(tmp, "checkout", "main")
            _write(os.path.join(tmp, "README.md"), "sibling commit on main\n")
            _git(tmp, "add", "-A")
            _git(tmp, "commit", "-m", "main advances")
            _git(tmp, "checkout", "feature")
            changed = check_pr.get_changed_files(tmp, "main")
            self.assertEqual(changed, [("M", "man-src/1/f/foo.md")])


if __name__ == "__main__":
    unittest.main()
