---
title: "fcft_rasterize_grapheme_utf32(3)"
name: "fcft_rasterize_grapheme_utf32"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_rasterize_grapheme_utf32/"
description: "fcft_rasterize_grapheme_utf32 – rasterize glyph(s) for a grapheme cluster"
---

<p>fcft_rasterize_grapheme_utf32 – rasterize glyph(s) for a grapheme cluster</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>const struct fcft_grapheme *fcft_rasterize_grapheme_utf32(</p><pre><code>struct fcft_font *font, size_t len, const uint32_t grapheme_cluster[static len], enum fcft_subpixel subpixel);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_rasterize_grapheme_utf32</b>() rasterizes the grapheme cluster <i>cluster</i> using the primary font, or one of the fallback fonts, in <i>font</i>.</p>
<p>Each cluster element is an UTF-32 encoded Unicode codepoint.</p>
<p>The fonts are searched for <i>all</i> codepoints in the grapheme cluster, starting with the primary font and then the custom fallback fonts, and finally the FontConfig provided fallback fonts.</p>
<p><i>subpixel</i> allows you to specify which subpixel mode to use. See <b>fcft_rasterize_char_utf32</b>() for details.</p> <h2>RETURN VALUE</h2>
<p>On error, NULL is returned.</p>
<p>On success, a pointer to a rasterized grapheme is returned. The grapheme is cached in fcft, making subsequent calls with the same arguments very fast (i.e. there is no need for programs to cache glyphs by themselves).</p>
<p>The grapheme object is managed by <i>font</i>. There is no need to explicitly free it; it is freed when <i>font</i> is destroyed (with <b>fcft_destroy</b>()).</p>
 <pre>struct fcft_grapheme {
    int cols;
    size_t count;
    const struct fcft_glyph **glyphs;
};</pre> <p><i>cols</i> is the number of &quot;columns&quot; the glyph occupies (effectively, <b>wcswidth</b>(<i>cluster</i><b>)</b>).</p>
<p><i>glyphs</i> is an array of <i>count</i> rasterized glyphs. See <b>fcft_rasterize_char_utf32</b>() for a description of <b>struct</b> <b>fcft_glyph</b>.</p> <h2>SEE ALSO</h2>
<p><b>fcft_destroy</b>(), <b>fcft_rasterize_char_utf32</b>(), <b>fcft_rasterize_text_run_utf32</b>()</p>
