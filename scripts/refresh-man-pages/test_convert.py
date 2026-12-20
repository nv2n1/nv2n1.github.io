#!/usr/bin/env python3
"""Unit tests for the pure helpers in convert.py (no container needed).

Run: python3 scripts/refresh-man-pages/test_convert.py
"""
import importlib.util
import os
import tempfile
import unittest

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

    def test_unknown_manlink_unwrapped_to_text(self):
        x = 'See <a class="link-man">nosuch(8)</a> for details.'
        self.assertEqual(convert.linkify(x, self.KNOWN),
                         "See nosuch(8) for details.")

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

if __name__ == "__main__":
    unittest.main()
