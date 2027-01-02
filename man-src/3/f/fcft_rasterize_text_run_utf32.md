---
title: "fcft_rasterize_text_run_utf32(3)"
name: "fcft_rasterize_text_run_utf32"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_rasterize_text_run_utf32/"
description: "fcft_rasterize_text_run_utf32 – rasterize a series of glyphs for a text string"
---

<p>fcft_rasterize_text_run_utf32 – rasterize a series of glyphs for a text string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>struct fcft_text_run *fcft_rasterize_text_run_utf32(</p><pre><code>struct fcft_font *font, size_t len, const uint32_t text[static len], enum fcft_subpixel subpixel);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_rasterize_text_run_utf32</b>() shapes and rasterizes the UTF-32 encoded Unicode string <i>text</i> into a series of glyphs using the primary font, and possibly one or more fallback fonts, in <i>font</i>.</p>
<p><i>subpixel</i> allows you to specify which subpixel mode to use. See <b>fcft_rasterize_char_utf32</b>() for details.</p>
<p>The string is first segmented into grapheme clusters using utf8proc. Each grapheme is assigned a font using the normal font lookup rules (see <b>fcft_rasterize_char_utf32</b>()).</p>
<p>Next, HarfBuzz is used to guess each grapheme's script (~language). Consecutiv graphemes that both have been assigned the same font, and belong to the same script are merged into a &quot;partial&quot; text run.</p>
<p>Finally, each partial text run is shaped with HarfBuzz.</p> <h2>RETURN VALUE</h2>
<p>On error, NULL is returned.</p>
<p>On success, a pointer to a dynamically allocated text-run is returned:</p>
 <pre>struct fcft_text_run {
    const struct fcft_glyph **glyphs;
    int *cluster;
    size_t count;
};</pre> <p>Both <i>glyphs</i> and <i>cluster</i> are arrays with <i>count</i> elements. <i>cluster</i> contains the character offsets (in the original string) of each corresponding glyph.</p>
<p>Note that the glyphs' <i>cols</i> member are invalid.</p>
<p>The text-run is not cached in fcft. The calling application may cache it for as long as it likes, including after the font has been destroyed.</p>
<p>The text-run must be free:d with <b>fcft_text_run_destroy</b>().</p> <h2>SEE ALSO</h2>
<p><b>fcft_text_run_destroy</b>(), <b>fcft_rasterize_char_utf32</b>(), <b>fcft_rasterize_grapheme_utf32</b>()</p>
