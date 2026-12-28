#!/usr/bin/env python3
"""Unit tests for the pure helpers in convert.py (no container needed).

Run: python3 scripts/refresh-man-pages/test_convert.py
"""
import importlib.util
import gzip
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

spec = importlib.util.spec_from_file_location(
    "convert", os.path.join(os.path.dirname(__file__), "convert.py"))
convert = importlib.util.module_from_spec(spec)
spec.loader.exec_module(convert)

# mdoc nested .Bl -tag lists: mandoc puts <dl> directly inside <dd>
NESTED_DL = ('<dl><dt>-a</dt><dd>outer<dl><dt>-b</dt><dd>inner</dd></dl>'
             '</dd><dt>-c</dt><dd>outer2</dd></dl>')

class TopLevelBlocks(unittest.TestCase):
    def test_nested_dl_is_one_span(self):
        x = "x " + NESTED_DL + " y"
        spans = convert.top_level_blocks(x)
        self.assertEqual(len(spans), 1)
        s, e = spans[0]
        self.assertEqual(x[s:e], NESTED_DL)

    def test_span_covers_whole_nested_list(self):
        x = "a<dl><dt>1</dt><dd>o<dl><dt>2</dt><dd>i</dd></dl></dd></dl>b"
        spans = convert.top_level_blocks(x)
        self.assertEqual(len(spans), 1)
        self.assertEqual(x[spans[0][0]:spans[0][1]], x[1:len(x) - 1])

class WrapBareText(unittest.TestCase):
    def test_bare_text_around_nested_dl(self):
        out = convert.wrap_bare_text("before " + NESTED_DL + " after")
        self.assertTrue(out.startswith("<p>before</p>"))
        self.assertTrue(out.endswith("<p>after</p>"))
        self.assertIn(NESTED_DL, out)
        inner = out[out.index("<dl>"):out.rindex("</dl>")]
        self.assertNotIn("<p>", inner)

    def test_ol_not_wrapped(self):
        out = convert.wrap_bare_text("intro\n<ol><li>one</li></ol>\ntail")
        self.assertNotIn("<p><ol>", out)
        self.assertIn("<ol><li>one</li></ol>", out)
        self.assertIn("<p>intro</p>", out)
        self.assertIn("<p>tail</p>", out)

    def test_no_double_wrap_of_paragraphs(self):
        x = '<h2>NAME</h2><p class="Pp">cmd - desc</p>'
        self.assertEqual(convert.wrap_bare_text(x), x)

    def test_plain_paragraph_untouched(self):
        x = "<p>already wrapped</p>"
        self.assertEqual(convert.wrap_bare_text(x), x)

class UnwrapBlockDivs(unittest.TestCase):
    def test_mixed_content_div(self):
        # systemctl(1) case: bare text plus a block inside one div
        x = '<div class="Bd-indent">lead-in <p>block</p></div>'
        self.assertEqual(convert.unwrap_block_divs(x), "<p>lead-in</p><p>block</p>")

    def test_inline_div_becomes_paragraph(self):
        self.assertEqual(convert.unwrap_block_divs("<div>just text</div>"),
                         "<p>just text</p>")

    def test_block_only_div_unwrapped(self):
        self.assertEqual(convert.unwrap_block_divs("<div><dl><dt>a</dt></dl></div>"),
                         "<dl><dt>a</dt></dl>")

class DecodeNumericEntities(unittest.TestCase):
    def test_decodes_non_ascii_only(self):
        out = convert.decode_numeric_entities("&#8211; &#160; &#38; &#60; &#62;")
        self.assertEqual(out, "\u2013 \u00a0 &#38; &#60; &#62;")

    def test_escapes_hugo_shortcode_delimiters(self):
        x = "<p><b>arg</b>={{<i>minutes</i>,<i>seconds</i>}} and {{%foo%}} and {{bar}}</p>"
        self.assertEqual(
            convert.escape_hugo_shortcodes(x),
            "<p><b>arg</b>=&#123;&#123;<i>minutes</i>,<i>seconds</i>}} and &#123;&#123;%foo%}} and {{bar}}</p>",
        )

    def test_run_mandoc_passes_timeout(self):
        from unittest import mock
        with mock.patch("convert.subprocess.run") as m_run:
            m_run.return_value = mock.Mock(stdout="<html></html>")
            out = convert.run_mandoc(".TH FOO 1\n", timeout=12)
            self.assertEqual(out, "<html></html>")
            self.assertEqual(m_run.call_args.kwargs.get("timeout"), 12)

class Linkify(unittest.TestCase):
    KNOWN = {"8": {"sshd"}, "7": {"feature_test_macros"}}

    def test_mdoc_manlink_anchor_gets_href(self):
        x = 'See <a class="link-man">sshd(8)</a> for details.'
        out = convert.linkify(x, self.KNOWN)
        self.assertEqual(out, 'See <a href="/docs/linux/man/8-sshd/">sshd</a>(8)'
                              ' for details.')

    def test_pattern_cannot_match_other_a_tags(self):
        # <abbr> must not be mistaken for an <a> element, even when its text
        # looks like a man reference (the old pattern rewrote it), and a real
        # anchor in the same text must still be linkified
        x = ('an <abbr>sshd(8)</abbr> and '
             '<a class="link-man">sshd(8)</a> for details.')
        out = convert.linkify(x, self.KNOWN)
        self.assertIn("<abbr>sshd(8)</abbr>", out)
        self.assertIn('<a href="/docs/linux/man/8-sshd/">sshd</a>(8)', out)

    def test_italic_ref_with_section_inside_tag(self):
        # curl(1) style: <i>libcurl(3)</i>
        x = '<p>See the <i>libcurl(3)</i> man page.</p>'
        out = convert.linkify(x, {"3": {"libcurl"}})
        self.assertEqual(out, '<p>See the <i><a href="/docs/linux/man/3-libcurl/">'
                              'libcurl</a>(3)</i> man page.</p>')

    def test_fix_name_dash(self):
        body = "<p><code>ssh</code> \u2014 OpenSSH remote login client</p>"
        out = convert.fix_name_dash(body)
        self.assertIn("\u2013", out)
        self.assertNotIn("\u2014", out)
        # already an en dash: untouched
        self.assertEqual(convert.fix_name_dash("<p>ls \u2013 list</p>"),
                         "<p>ls \u2013 list</p>")

    def test_linkify_guards_non_tcl_prefixed_3tcl_3tk_refs(self):
        known = {"3": {"file", "open", "source", "exit", "tcl_alloc", "tk_createwindow"}}
        html = "<p>See file(3tcl), open(3tcl), exit(3tcl), Tcl_Alloc(3tcl), Tk_CreateWindow(3tk), fopen(3).</p>"
        out = convert.linkify(html, known)
        self.assertNotIn("/docs/linux/man/3-file/", out)
        self.assertNotIn("/docs/linux/man/3-open/", out)
        self.assertNotIn("/docs/linux/man/3-exit/", out)
        self.assertIn('/docs/linux/man/3-tcl_alloc/">Tcl_Alloc</a>(3tcl)', out)
        self.assertIn('/docs/linux/man/3-tk_createwindow/">Tk_CreateWindow</a>(3tk)', out)

    def test_extract_description_preserves_upstream_case(self):
        html = "<h2>NAME</h2><p>F_NOTIFY - file and directory change notification</p>"
        self.assertEqual(
            convert.extract_description(html, "f_notify"),
            "F_NOTIFY \u2013 file and directory change notification",
        )
        html2 = "<h2>NAME</h2><p>EVP_BytesToKey - password based encryption routine</p>"
        self.assertEqual(
            convert.extract_description(html2, "evp_bytestokey"),
            "EVP_BytesToKey \u2013 password based encryption routine",
        )

    def test_fix_name_dash_after_name_heading(self):
        # POSIX pages start with PROLOG, so the NAME paragraph is not the
        # first element of the body
        body = ("<h2>PROLOG</h2>\n<p>This manual page is part of POSIX.</p>"
                "<h2>NAME</h2>\n<p>alias \u2014 define aliases</p>")
        out = convert.fix_name_dash(body)
        self.assertIn("<p>alias \u2013 define aliases</p>", out)
        self.assertNotIn("\u2014", out)

    def test_unknown_manlink_unwrapped_to_text(self):
        x = 'See <a class="link-man">nosuch(8)</a> for details.'
        self.assertEqual(convert.linkify(x, self.KNOWN),
                         "See nosuch(8) for details.")

    def test_non_manref_hrefless_anchor_unwrapped(self):
        # Upstream mdoc pages sometimes misuse .Xr for a URL (e.g. acl(5))
        x = '<p><a class="Xr">https://example.org/spec.html</a></p>'
        self.assertEqual(convert.linkify(x, self.KNOWN),
                         "<p>https://example.org/spec.html</p>")

    def test_dotted_name_links_to_slug(self):
        x = "<p>See <b>mkfs.btrfs</b>(8) and mount.ceph(8).</p>"
        known = {"8": {"mkfs-btrfs", "mount-ceph"}}
        out = convert.linkify(x, known)
        self.assertIn('<b><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a></b>(8)', out)
        self.assertIn('<a href="/docs/linux/man/8-mount-ceph/">mount.ceph</a>(8)', out)

    def test_strip_inline_so_stubs_only_on_full_pages(self):
        full = "<h2>OVERVIEW</h2>\n<p>Intro.</p>\n<p>See the file man1/zshmisc.1.</p>\n<h2>FILES</h2>\n<p>f</p>"
        self.assertNotIn("See the file", convert.strip_inline_so_stubs(full))
        stub = "<p>See the file man1/pdftex.1.</p>"
        self.assertEqual(convert.strip_inline_so_stubs(stub), stub)

    def test_external_links_untouched(self):
        x = 'site <a href="https://example.net/">x(8)</a> end'
        self.assertEqual(convert.linkify(x, self.KNOWN), x)

    def test_bold_reference_linked(self):
        out = convert.linkify("<p><b>sshd</b>(8) daemon</p>", self.KNOWN)
        self.assertIn('<a href="/docs/linux/man/8-sshd/">sshd</a>', out)

class SynopsisToPre(unittest.TestCase):
    def test_keeps_ol_block(self):
        x = ('<h2>SYNOPSIS</h2><p>prog [options]</p>'
             '<ol><li>a</li></ol><h2>DESCRIPTION</h2><p>body</p>')
        out = convert.synopsis_to_pre(x)
        self.assertIn("<ol><li>a</li></ol>", out)
        self.assertNotIn("<p><ol>", out)

    def test_gnu_synopsis_becomes_pre(self):
        x = '<h2>SYNOPSIS</h2><p><b>prog</b> [options]...</p><h2>DESC</h2><p>d</p>'
        out = convert.synopsis_to_pre(x)
        self.assertIn("<pre><code>prog [options]...</code></pre>", out)

class FindSource(unittest.TestCase):
    def _setup_man(self, tmp, sec, files):
        d = os.path.join(tmp, f"man{sec}")
        os.makedirs(d, exist_ok=True)
        for name in files:
            open(os.path.join(d, name), "w").close()

    def test_missing_page_does_not_match_prefix_sibling(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._setup_man(tmp, "1", ["ssh-add.1.gz", "catchsegv.1.gz"])
            old = convert.MAN_ROOT
            convert.MAN_ROOT = tmp
            try:
                self.assertEqual(convert.find_source("1", "ssh"), (None, "1"))
                self.assertEqual(convert.find_source("1", "cat"), (None, "1"))
            finally:
                convert.MAN_ROOT = old

    def test_resolves_ws_implementation_suffix(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._setup_man(tmp, "8", ["sudo.ws.8.gz"])
            old = convert.MAN_ROOT
            convert.MAN_ROOT = tmp
            try:
                path, sec = convert.find_source("8", "sudo")
                self.assertEqual(sec, "8")
                self.assertTrue(path.endswith("/man8/sudo.ws.8.gz"))
            finally:
                convert.MAN_ROOT = old

    def test_resolves_mixed_case_filename(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._setup_man(tmp, "4", ["ttyS.4.gz"])
            old = convert.MAN_ROOT
            convert.MAN_ROOT = tmp
            try:
                path, sec = convert.find_source("4", "ttys")
                self.assertEqual(sec, "4")
                self.assertIsNotNone(path)
                self.assertTrue(os.path.isfile(path))
                self.assertEqual(os.path.basename(path).lower(), "ttys.4.gz")
            finally:
                convert.MAN_ROOT = old

    def test_resolves_mixed_case_subsection_suffixes(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._setup_man(tmp, "3", [
                "EVP_CIPHER_CTX_new.3ssl.gz",
                "Tcl_Alloc.3tcl.gz",
                "Foo.3.gz",
                "Foo.3ssl.gz",
            ])
            self._setup_man(tmp, "2", ["F_ADD_SEALS.2const.gz"])
            old = convert.MAN_ROOT
            convert.MAN_ROOT = tmp
            try:
                path, sec = convert.find_source("3", "evp_cipher_ctx_new")
                self.assertEqual(sec, "3")
                self.assertEqual(os.path.basename(path), "EVP_CIPHER_CTX_new.3ssl.gz")

                path, sec = convert.find_source("3", "tcl_alloc")
                self.assertEqual(os.path.basename(path), "Tcl_Alloc.3tcl.gz")

                path, sec = convert.find_source("2", "f_add_seals")
                self.assertEqual(os.path.basename(path), "F_ADD_SEALS.2const.gz")

                # Plain section wins over subsection suffix on case-insensitive lookup
                path, sec = convert.find_source("3", "foo")
                self.assertEqual(os.path.basename(path).lower(), "foo.3.gz")
            finally:
                convert.MAN_ROOT = old


class RunBatch(unittest.TestCase):
    def test_per_page_exception_does_not_abort_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            outdir = os.path.join(tmp, "out")

            def fake_render(sec, name, known, mode="update"):
                if name == "boom":
                    raise RuntimeError("corrupt roff")
                fm = {"title": f"{name}({sec})", "name": name, "section": sec,
                      "letter": name[0], "url": f"/docs/linux/man/{sec}-{name}/",
                      "description": f"{name} \u2013 ok"}
                return fm, f"<p>{name} \u2013 ok</p>", {
                    "spec": f"{sec}:{name}", "status": mode,
                    "src": f"/usr/share/man/man{sec}/{name}.{sec}.gz",
                    "description": fm["description"],
                }

            with mock.patch.object(convert, "render", side_effect=fake_render):
                n_ok = convert.run_batch(
                    [("1", "boom", "update"), ("1", "ok", "update")],
                    outdir, {}, workers=1, quiet=True,
                )
            self.assertEqual(n_ok, 1)
            with open(os.path.join(outdir, "report.jsonl"), encoding="utf-8") as f:
                recs = [json.loads(l) for l in f]
            self.assertEqual(len(recs), 2)
            self.assertEqual(recs[0]["status"], "error")
            self.assertIn("RuntimeError", recs[0]["error"])
            self.assertEqual(recs[1]["status"], "update")
            self.assertTrue(os.path.isfile(recs[1]["path"]))

    def test_multiprocess_workers_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            batch = os.path.join(tmp, "batch.txt")
            outdir = os.path.join(tmp, "out")
            manifest = os.path.join(tmp, "manifest.jsonl")
            with open(batch, "w", encoding="utf-8") as f:
                f.write("1:missing_a\n2:missing_b\n")
            open(manifest, "w", encoding="utf-8").close()

            env = os.environ.copy()
            env["MAN_ROOT"] = tmp
            script = os.path.join(os.path.dirname(__file__), "convert.py")
            res = subprocess.run(
                [sys.executable, script, batch, outdir, manifest,
                 "--workers", "2", "--quiet"],
                env=env, capture_output=True, text=True,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            with open(os.path.join(outdir, "report.jsonl"), encoding="utf-8") as f:
                recs = [json.loads(l) for l in f]
            self.assertEqual([r["spec"] for r in recs], ["1:missing_a", "2:missing_b"])
            self.assertTrue(all(r["status"] == "missing" for r in recs))

class ReadSourceSoInclude(unittest.TestCase):
    def test_follows_so_include_to_gz_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            man1 = os.path.join(tmp, "man1")
            os.makedirs(man1)
            target = os.path.join(man1, "pdftex.1.gz")
            with gzip.open(target, "wb") as f:
                f.write(b".TH PDFTEX 1\n.SH NAME\npdftex \\- PDF output from TeX\n")
            stub = os.path.join(man1, "pdflatex.1")
            with open(stub, "w", encoding="utf-8") as f:
                f.write(".so man1/pdftex.1\n")
            orig = convert.MAN_ROOT
            convert.MAN_ROOT = tmp
            try:
                content = convert.read_source(stub)
            finally:
                convert.MAN_ROOT = orig
            self.assertIn("PDF output from TeX", content)

    def test_so_cycle_does_not_infinite_loop(self):
        with tempfile.TemporaryDirectory() as tmp:
            man1 = os.path.join(tmp, "man1")
            os.makedirs(man1)
            a = os.path.join(man1, "a.1")
            b = os.path.join(man1, "b.1")
            with open(a, "w", encoding="utf-8") as f:
                f.write(".so man1/b.1\n")
            with open(b, "w", encoding="utf-8") as f:
                f.write(".so man1/a.1\n")
            orig = convert.MAN_ROOT
            convert.MAN_ROOT = tmp
            try:
                content = convert.read_source(a)
            finally:
                convert.MAN_ROOT = orig
            self.assertIn(".so ", content)

    def test_follows_sibling_so_with_comments(self):
        with tempfile.TemporaryDirectory() as tmp:
            man1 = os.path.join(tmp, "man1")
            os.makedirs(man1)
            with open(os.path.join(man1, "pdftex.1"), "w", encoding="utf-8") as f:
                f.write(".TH PDFTEX 1\n.SH NAME\npdftex \\- PDF output from TeX\n")
            stub = os.path.join(man1, "pdflatex.1")
            with open(stub, "w", encoding="utf-8") as f:
                f.write('\\" -*- nroff -*-\n. so pdftex.1 \\" alias\n')
            orig = convert.MAN_ROOT
            convert.MAN_ROOT = tmp
            try:
                content = convert.read_source(stub)
            finally:
                convert.MAN_ROOT = orig
            self.assertIn("PDF output from TeX", content)

    def test_rejects_path_traversal_and_absolute_so_targets(self):
        with tempfile.TemporaryDirectory() as tmp:
            man_root = os.path.join(tmp, "man")
            man1 = os.path.join(man_root, "man1")
            os.makedirs(man1)
            secret = os.path.join(tmp, "secret.txt")
            with open(secret, "w", encoding="utf-8") as f:
                f.write("TOP_SECRET\n")
            rel_stub = os.path.join(man1, "rel.1")
            abs_stub = os.path.join(man1, "abs.1")
            with open(rel_stub, "w", encoding="utf-8") as f:
                f.write(".so ../../secret.txt\n")
            with open(abs_stub, "w", encoding="utf-8") as f:
                f.write(f".so {secret}\n")
            orig = convert.MAN_ROOT
            convert.MAN_ROOT = man_root
            try:
                self.assertNotIn("TOP_SECRET", convert.read_source(rel_stub))
                self.assertNotIn("TOP_SECRET", convert.read_source(abs_stub))
            finally:
                convert.MAN_ROOT = orig

    def test_missing_so_target_returns_original_stub(self):
        with tempfile.TemporaryDirectory() as tmp:
            man1 = os.path.join(tmp, "man1")
            os.makedirs(man1)
            stub = os.path.join(man1, "dangling.1")
            with open(stub, "w", encoding="utf-8") as f:
                f.write(".so man1/nonexistent.1\n")
            orig = convert.MAN_ROOT
            convert.MAN_ROOT = tmp
            try:
                content = convert.read_source(stub)
            finally:
                convert.MAN_ROOT = orig
            self.assertEqual(content, ".so man1/nonexistent.1\n")

    def test_linkify_after_p_tag_and_no_partial_suffix_match(self):
        known = {
            "8": {"mkfs-btrfs", "btrfs", "btrfs-quota", "quota"},
        }
        html = "<p>mkfs.btrfs(8), btrfs-quota(8), foo.btrfs(8), bar-quota(8)</p>"
        out = convert.linkify(html, known)
        self.assertIn('<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8)', out)
        self.assertIn('<a href="/docs/linux/man/8-btrfs-quota/">btrfs-quota</a>(8)', out)
        # Unknown dotted/hyphenated names must not partially link their suffix
        self.assertIn(", foo.btrfs(8), bar-quota(8)</p>", out)

    def test_normalize_esc_bytes_and_validate_control_char(self):
        self.assertEqual(convert.normalize_esc_bytes("cmd | \x1b\n"), "cmd | \\\n")
        import validate
        md = (
            '---\n'
            'title: "demo(1)"\n'
            'name: "demo"\n'
            'section: "1"\n'
            'letter: "d"\n'
            'url: "/docs/linux/man/1-demo/"\n'
            'description: "demo \u2013 tool"\n'
            '---\n\n'
            '<p>demo \u2013 tool</p>\n<p>bad \x1b char</p>\n'
        )
        codes = [c for c, _ in validate.validate_content(md)]
        self.assertIn("control_char", codes)

    def test_synopsis_collapses_soft_wraps_and_keeps_br(self):
        html = (
            "<h2>SYNOPSIS</h2>\n"
            "<p><b>void avc_entry_ref_init(struct avc_entry_ref\n"
            "    *</b><i>aeref</i><b>);</b></p>\n"
            "<p><b>int avc_has_perm(security_id_t </b><i>ssid</i><b>,\n"
            "    security_id_t </b><i>tsid</i><b>,</b>\n"
            "  <br/>\n"
            "  <b>security_class_t </b><i>tclass</i><b>, access_vector_t\n"
            "    </b><i>requested</i><b>);</b>\n"
            "  <br/>\n"
            "</p>\n"
            "<h2>DESCRIPTION</h2>\n"
        )
        out = convert.synopsis_to_pre(html)
        expected = (
            "<h2>SYNOPSIS</h2>\n"
            "<pre><code>void avc_entry_ref_init(struct avc_entry_ref *aeref);\n"
            "int avc_has_perm(security_id_t ssid, security_id_t tsid,\n"
            "security_class_t tclass, access_vector_t requested);</code></pre>"
            "<h2>DESCRIPTION</h2>\n"
        )
        self.assertEqual(out, expected)

    def test_synopsis_prose_stays_paragraph_while_cli_becomes_pre(self):
        prose = (
            "<h2>SYNOPSIS</h2>\n"
            "<p>The Double Buffer Extension (DBE) provides a standard way to utilize\n"
            "double-buffering within the framework of the X Window System. Double-buffering\n"
            "uses two buffers, called front and back, which hold images.</p>\n"
            "<h2>DESCRIPTION</h2>\n"
        )
        out_prose = convert.synopsis_to_pre(prose)
        self.assertIn("<p>The Double Buffer Extension (DBE)", out_prose)
        self.assertNotIn("<pre><code>", out_prose)

        cli = (
            "<h2>SYNOPSIS</h2>\n"
            "<p><b>demo</b> [<i>OPTION</i>]... [<i>FILE</i>]...</p>\n"
            "<h2>DESCRIPTION</h2>\n"
        )
        out_cli = convert.synopsis_to_pre(cli)
        self.assertIn("<pre><code>demo [OPTION]... [FILE]...</code></pre>", out_cli)

    def test_clean_external_artifacts(self):
        html = (
            '<p>See <a href="index.html#commonoptions"> <br/> Common Options</a> '
            'and <a href="file:///usr/share/doc/foo.txt">foo.txt</a> '
            'and <a href="/docs/linux/man/1-ls/">ls</a>(1).</p>\n'
            '<p><code>memcached_st</code> &lt;#_CPPv412memcached_st&gt; '
            '<code>MEMCACHED_SUCCESS</code> &lt;#c.MEMCACHED_SUCCESS&gt; '
            '<a href="/docs/linux/man/1-memcached/">memcached</a>(1) '
            '&lt;https://linux.die.net/man/1/memcached&gt;</p>'
        )
        out = convert.clean_external_artifacts(html)
        self.assertIn("See Common Options and foo.txt and ", out)
        self.assertIn('<a href="/docs/linux/man/1-ls/">ls</a>(1)', out)
        self.assertNotIn("index.html", out)
        self.assertNotIn("file:///", out)
        self.assertNotIn("_CPPv4", out)
        self.assertNotIn("#c.", out)
        self.assertNotIn("linux.die.net", out)

    def test_clean_empty_sphinx_angles_gated_on_sphinx(self):
        non_sphinx = (
            "<p>Use <code>template&lt;&gt;</code>, Perl <code>&lt;&gt;</code>, "
            "or shell <code>[n]&lt;&gt;word</code> and <code>-fmodule-mapper=&lt;&gt;</code>.</p>"
        )
        # Non-Sphinx pages must preserve legitimate <> syntax untouched
        self.assertEqual(convert.clean_external_artifacts(non_sphinx, is_sphinx=False), non_sphinx)

        sphinx = (
            "<p>Initializes <code>bson_t</code> &lt;&gt; via <code>bson_init()</code> &lt;&gt;.</p>\n"
            "<pre>bson_iter_binary_equal() &lt;&gt;\nbson_iter_key_len() &lt;&gt; to get length.\n"
            "template&lt;&gt; struct Foo {};</pre>"
        )
        out = convert.clean_external_artifacts(sphinx, is_sphinx=True)
        self.assertEqual(
            out,
            "<p>Initializes <code>bson_t</code> via <code>bson_init()</code>.</p>\n"
            "<pre>bson_iter_binary_equal()\nbson_iter_key_len() to get length.\n"
            "template&lt;&gt; struct Foo {};</pre>",
        )

    def test_extract_description_falls_back_to_description_section(self):
        body = (
            "<pre><code>void bson_init (bson_t *b);</code></pre>\n"
            "<h2>DESCRIPTION</h2>\n"
            "<p>The <code>bson_init()</code> function shall initialize a stack-allocated bson_t. "
            "More details follow.</p>"
        )
        self.assertEqual(
            convert.extract_description(body, "bson_init"),
            "bson_init \u2013 The bson_init() function shall initialize a stack-allocated bson_t.",
        )

    def test_extract_description_skips_admonitions_falls_back_after_pre_and_double_dash(self):
        # Leading Warning: admonition and Note: label+body pair both skipped
        admon_body = (
            "<p><b>Warning:</b></p>\n<p>Deprecated API.</p>\n"
            "<h2>DESCRIPTION</h2>\n<p><b>Note:</b></p>\n"
            "<p>To pass additional options, use another function.</p>\n"
            "<p>Provides a MongoDB GridFS implementation &lt;https://example.com/docs/.&gt;.</p>"
        )
        self.assertEqual(
            convert.extract_description(admon_body, "mongoc_gridfs_t"),
            "mongoc_gridfs_t \u2013 Provides a MongoDB GridFS implementation.",
        )

        # Grammatical inline URLs (no trailing dot inside <>) are preserved
        url_body = (
            "<pre><code>void bson_iter_symbol (void);</code></pre>\n"
            "<h2>DESCRIPTION</h2>\n"
            "<p>Defined in the BSON spec at &lt;http://bsonspec.org&gt;.</p>"
        )
        self.assertEqual(
            convert.extract_description(url_body, "bson_iter_symbol"),
            "bson_iter_symbol \u2013 Defined in the BSON spec at <http://bsonspec.org>.",
        )

        # Post-</pre> fallback when DESCRIPTION is absent
        post_pre = (
            "<pre><code>void mongoc_database_destroy (mongoc_database_t *db);</code></pre>\n"
            "<p>Releases all resources associated with db.</p>"
        )
        self.assertEqual(
            convert.extract_description(post_pre, "mongoc_database_destroy"),
            "mongoc_database_destroy \u2013 Releases all resources associated with db.",
        )

        # Double-dash separator (apt-file Pod::Man style) and multi-name single-dash before --
        double_dash = "<p>apt-file -- APT package searching utility</p>"
        self.assertEqual(
            convert.extract_description(double_dash, "apt-file"),
            "apt-file \u2013 APT package searching utility",
        )
        multi = "<p>foo, bar - baz -- qux</p>"
        self.assertEqual(
            convert.extract_description(multi, "foo"),
            "foo, bar \u2013 baz -- qux",
        )

        # Empty NAME descriptions (e.g. libxcb "xcb_dpms_capable \- ") still use en dash
        self.assertEqual(
            convert.extract_description("<p>xcb_dpms_capable -</p>", "xcb_dpms_capable"),
            "xcb_dpms_capable \u2013",
        )
        self.assertEqual(
            convert.extract_description("<p>foo, bar - </p>", "foo"),
            "foo, bar \u2013",
        )

    def test_extract_description_collapses_long_alias_list_and_caps_length(self):
        # 1. Giant OpenSSL-style comma-separated alias list (>220 chars) collapses
        # to this page's symbol (preserving upstream casing) + summary.
        aliases = [f"SYM_{i:03d}_func" for i in range(20)] + ["X509_ACERT_free", "X509_dup"]
        html = f"<h2>NAME</h2><p>{', '.join(aliases)} - ASN1 object utilities</p>"
        self.assertGreater(len(html), 220)
        self.assertEqual(
            convert.extract_description(html, "x509_acert_free"),
            "X509_ACERT_free \u2013 ASN1 object utilities",
        )

        # 2. Alias list (>220 chars) without matching page name falls back to name.
        self.assertEqual(
            convert.extract_description(html, "other_sym"),
            "other_sym \u2013 ASN1 object utilities",
        )

        # 3. Short alias list (<=220 chars) is preserved untouched.
        short_html = "<h2>NAME</h2><p>foo, bar, baz - small helper group</p>"
        self.assertEqual(
            convert.extract_description(short_html, "foo"),
            "foo, bar, baz \u2013 small helper group",
        )

        # 4. Long prose with en dash and no comma on left is not collapsed,
        # and is word-boundary truncated with "..." to <= 220 chars.
        prose_tail = " ".join(["description"] * 25)
        prose_html = f"<h2>NAME</h2><p>mycmd - {prose_tail}</p>"
        out = convert.extract_description(prose_html, "mycmd")
        self.assertTrue(out.startswith("mycmd \u2013 description "))
        self.assertTrue(out.endswith("..."))
        self.assertLessEqual(len(out), 220)

        # 5. Long dashless comma-separated list is truncated on a word boundary
        # with no trailing comma before "...".
        dashless = ", ".join([f"OSSL_CMP_LOG_SYMBOL_{i:02d}" for i in range(15)])
        out_dashless = convert.extract_description(f"<p>{dashless}</p>", "ossl_cmp_log_symbol_00")
        self.assertTrue(out_dashless.endswith("..."))
        self.assertFalse(out_dashless.endswith(",..."))
        self.assertLessEqual(len(out_dashless), 220)

    def test_clean_sphinx_local_anchors_gated_on_sphinx(self):
        html = "<p>See Custom Log Handlers &lt;#custom-log-handlers&gt;.</p>"
        self.assertEqual(convert.clean_external_artifacts(html, is_sphinx=False), html)
        self.assertEqual(
            convert.clean_external_artifacts(html, is_sphinx=True),
            "<p>See Custom Log Handlers.</p>",
        )

    def test_fix_pod_heading_leaks(self):
        html = (
            "<pre><code>int OSSL_CMP_exec(void);\n"
            "=head1 DESCRIPTION</code></pre><p>Body text.</p>"
        )
        self.assertEqual(
            convert.fix_pod_heading_leaks(html),
            "<pre><code>int OSSL_CMP_exec(void);</code></pre><h2>DESCRIPTION</h2>\n<p>Body text.</p>",
        )
        # Ordinary Pod::* prose referencing =head1 DESCRIPTION must stay untouched.
        prose = "<p>Use <code>=head1 DESCRIPTION</code> in POD docs.</p>"
        self.assertEqual(convert.fix_pod_heading_leaks(prose), prose)


if __name__ == "__main__":
    unittest.main()
