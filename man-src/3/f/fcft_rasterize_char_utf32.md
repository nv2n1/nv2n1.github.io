---
title: "fcft_rasterize_char_utf32(3)"
name: "fcft_rasterize_char_utf32"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_rasterize_char_utf32/"
description: "fcft_rasterize_char_utf32 – rasterize a glyph for a single UTF-32 codepoint"
---

<p>fcft_rasterize_char_utf32 – rasterize a glyph for a single UTF-32 codepoint</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>const struct fcft_glyph *fcft_rasterize_char_utf32(</p><pre><code>struct fcft_font *font, uint32_t cp, enum fcft_subpixel subpixel);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_rasterize_char_utf32</b>() rasterizes the UTF-32 encoded Unicode codepoint <i>cp</i> using the primary font, or one of the fallback fonts, in <i>font</i>.</p>
<p><i>cp</i> is first searched for in the primary font. If not found, the fallback fonts are searched (in the order they were specified in <b>fcft_from_name</b>()). If not found in any of the fallback fonts, the FontConfig fallback list for the primary font is searched.</p>
<p><i>subpixel</i> allows you to specify which subpixel mode to use. It is one of:</p>
 <pre>enum fcft_subpixel {
    FCFT_SUBPIXEL_DEFAULT,
    FCFT_SUBPIXEL_NONE,
    FCFT_SUBPIXEL_HORIZONTAL_RGB,
    FCFT_SUBPIXEL_HORIZONTAL_BGR,
    FCFT_SUBPIXEL_VERTICAL_RGB,
    FCFT_SUBPIXEL_VERTICAL_BGR,
};</pre> <p>If <b>FCFT_SUBPIXEL_DEFAULT</b> is specified, the subpixel mode configured in FontConfig is used. If <b>FCFT_SUBPIXEL_NONE</b> is specified, grayscale antialiasing will be used. For all other values, the specified mode is used.</p>
<p>Note that if antialiasing has been disabled (in FontConfig, either globally, or specifically for the current font), then <i>subpixel</i> is ignored.</p>
<p>The intention is to enable programs to use per-monitor subpixel modes. Incidentally, <b>enum fcft_subpixel</b> matches <b>enum</b> <b>wl_output_subpixel</b>, the enum used in Wayland.</p>
<p>Note: you probably do not want to use anything other than <b>FCFT_SUBPIXEL_NONE</b> if blending with a transparent background.</p> <h2>RETURN VALUE</h2>
<p>On error, NULL is returned.</p>
<p>On success, a pointer to a rasterized glyph is returned. The glyph is cached in fcft, making subsequent calls with the same arguments very fast (i.e. there is no need for programs to cache glyphs by themselves).</p>
<p>The glyph object is managed by <i>font</i>. There is no need to explicitly free it; it is freed when <i>font</i> is destroyed (with <b>fcft_destroy</b>()).</p>
 <pre>struct fcft_glyph {
    uint32_t cp;
    int cols;
    const char *font_name;
    pixman_image_t *pix;
    int x;
    int y;
    int width;
    int height;
    struct {
        int x;
        int y;
    } advance;
    bool is_color_glyph;
};</pre> <p><i>cp</i> is the same <i>cp</i> from the <b>fcft_rasterize_char_utf32</b>() call.</p>
<p><i>cols</i> is the number of &quot;columns&quot; the glyph occupies (effectively, <b>wcwidth</b>(<i>cp</i><b>)</b>). Note that this value will be incorrect if wide characters (<b>wchar_t</b>) is not UTF-32 encoded in the current locale.</p>
<p><i>pix</i> is the rasterized glyph. Its format depends on a number of factors, but will be one of <b>PIXMAN_a1</b>, <b>PIXMAN_a8</b>, <b>PIXMAN_x8r8g8b8</b>, <b>PIXMAN_a8r8g8b8</b>. Use <b>pixman_image_get_format</b>() to find out which one it is.</p>

<p><b>PIXMAN_a1</b> corresponds to <b>FT_PIXEL_MODE_MONO</b>. I.e. the glyph is an un-antialiased bitmask. Use as a mask when blending.</p><p><b>PIXMAN_a8</b> corresponds to <b>FT_PIXEL_MODE_GRAY</b>. I.e. the glyph is a grayscale antialiased bitmask. Use as a mask when blending.</p>
<p><b>PIXMAN_x8r8g8b8</b> corresponds to either <b>FT_PIXEL_MODE_LCD</b> or <b>FT_PIXEL_MODE_LCD_V</b>. <b>pixman_image_set_component_alpha</b>() has been called by fcft for you. Use as a mask when blending.</p>
<p><b>PIXMAN_a8r8g8b8</b> corresponds to <b>FT_PIXEL_MODE_BGRA</b>. I.e. the glyph is a plain RGBA image. Use as source when blending.</p> <p><i>x</i> is the glyph's horizontal offset, in pixels. Add this to the current pen position when blending.</p>
<p><i>y</i> is the glyph's vertical offset, in pixels. Add this to the current pen position when blending.</p>
<p><i>width</i> is the glyph's width, in pixels. Use as 'width' argument when blending.</p>
<p><i>height</i> is the glyph's height, in pixels. Use as 'height' argument when blending.</p>
<p><i>advance</i> is the glyph's 'advance', in pixels. Add this to the pen position after blending; <i>x</i> for a horizontal layout and <i>y</i> for a vertical layout.</p>
<p><i>is_color_glyph</i> is true if the glyph is a color glyph, typically an emoji. When true, the glyph should be composited OVER the destination surface, instead of being used as a mask.</p> <h2>EXAMPLE</h2>
<p>See <b>fcft_from_name</b>()</p> <h2>SEE ALSO</h2>
<p><b>fcft_destroy</b>(), <b>fcft_kerning</b>(), <b>fcft_rasterize_grapheme_utf32</b>(), <b>fcft_rasterize_text_run_utf32</b>()</p>
