---
title: "fcft_from_name2(3)"
name: "fcft_from_name2"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_from_name2/"
description: "fcft_from_name – instantiate a new font"
---

<p>fcft_from_name – instantiate a new font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>struct fcft_font *fcft_from_name2(</p><pre><code>size_t count, const char *names[static count], const char *attributes, const struct fcft_font_options *options);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_from_name2</b>() instantiates a new fcft font object from the FontConfig formatted font names. The first element in <i>names</i> is the primary font, and the remaining elements (if any) are fallback fonts.</p>
<p>You <b>must</b> supply at least one font name.</p>
<p>All aspects of the font (size, DPI, variant etc) are configured through the font <i>name</i>, using colon separated <b>attribute=value</b> pairs (e.g. <b>&quot;Serif:size=26:slant=italic&quot;</b>).</p>
<p><i>attributes</i> is a convenient way to apply a set of attributes to all fonts in <i>names</i>. <i>attributes</i> may be NULL, in which case no extra attributes are appended to the strings in <i>names</i>.</p>
<p>The font size is set as part of the font name: e.g. <b>Helvetica:size=12</b>, or <b>Helvetica:pixelsize=12</b>.</p>
<p>To implement desktop scaling, simply multiply the font's size with the desktop scaling factor.</p>
<p>The primary font will be instantiated immediately, and any failure to do so will result in an error. Fallback fonts are instantiated on demand, and any failure to do so will result in the that fallback font being ignored, and the next one in the list is tried instead.</p>
<p>Rendering details can be controlled through the <i>options</i> parameter. You <b>must not</b> allocate <i>options</i> yourself; use <b>fcft_font_options_create</b>(3). You can also pass <b>NULL</b>; it is the same thing as using the value returned from <b>fcft_font_options_create</b>(3) directly, without modifying it (i.e. you get the default options).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fcft_from_name2</b>() returns a pointer to an allocated <b>fcft_font</b> object. On error, NULL is returned.</p>
 <pre>struct fcft_font {
    int height;
    int descent;
    int ascent;
    struct {
        int x;
        int y;
    } max_advance;
    struct {
        int x;
        int y;
    } space_advance;
    struct {
        int position;
        int thickness;
    } underline;
    struct {
        int position;
        int thickness;
    } strikeout;
};</pre> <p><i>height</i> is the line height, in pixels.</p>
<p><i>descent</i> is the distance between the baseline and the font's lowest descending glyph, in pixels. In fcft's case, it is generally positive (a negative value means the <i>descent</i> stretches <b>up</b> from the baseline).</p>
<p><i>ascent</i> is the distance between the baseline and the font's highest ascending glyph, in pixels. Generally a positive number (a negative value means the <i>ascent</i> stretches <b>down</b> below the baseline).</p>
<p><i>ascent</i> + <i>descent</i> is often the same as <i>height</i>, but not necessarily. <i>height</i> may be larger, meaning the font intentionally adds extra (vertical) space between lines. Or it may be smaller, in which case lines overlap.</p>
<p><i>max_advance</i> is the amount, in pixels, the font's widest glyph advances the pen position; <i>x</i> for a horizontal layout, and <i>y</i> for a vertical layout.</p>
<p><i>space_advance</i> is the amount, in pixels, the glyph for <b>space</b> (0x20) advances the pen position; <i>x</i> for a horizontal layout, and <i>y</i> for a vertical layout.</p>
<p><i>underline</i> describes how to render underlines. <i>position</i> is the distance, in pixels, from the baseline. A positive value means <b>above</b> the baseline, and a negative value means <b>below</b> the baseline. <i>thickness</i> is the line's thickness, in pixels.</p>
<p><i>strikeout</i> describes how to render strikeouts. See <i>underline</i> for a description of its members.</p> <h2>EXAMPLE</h2>
<p>In this example, we instantiate <i>Times New Roman</i> at a point size of 8 as the primary font.</p>
<p>We also tell it to use <i>Serif Bold</i> (point size 10) as a fallback font (note that it is usually better to let FontConfig handle fallback to generic fonts like this).</p>
<p>Furthermore, both fonts will be <i>Italic</i>, and will be using DPI=140.</p>
<p>We then proceed to render the string <i>hello world</i>. You are assumed to know how to create and use a pixman image. This example only shows how one can use fcft to instantiate a font, rasterize glyphs and then blend them onto a target pixman image.</p>
 <pre>#include &lt;stdlib.h&gt;
#include &lt;uchar.h&gt;
#include &lt;fcft/fcft.h&gt;
int
main(void)
{
    setlocale(LC_CTYPE, &quot;en_US.UTF-8&quot;);
    if (!fcft_set_scaling_filter(FCFT_SCALING_FILTER_LANCZOS3))
       return EXIT_FAILURE;
    struct fcft_font_options *options = fcft_font_options_create();
    /* Optionally override default options here */
    struct fcft_font *font = fcft_from_name2(
        2,
        (const char *[]){
            &quot;Times New Roman:size=8&quot;,
            &quot;Serif:size=10:weight=bold&quot;,
        },
        &quot;slant=italic:dpi=140&quot;,
        options);
    fcft_font_options_destroy(options);
    if (font == NULL)
        return EXIT_FAILURE;
    /* Here you need to instantiate a 'target' pixman image, to blend
       with */
    pixman_image_t *canvas = ...;
    /* String to print */
    static const char32_t const hello[] = U&quot;hello world&quot;;
    /*
     * Pen position in canvas. The numbers chosen here are more or less
     * random. Note however, that the composite calls below assume 'y'
     * is the font's baseline (and thus the glyphs will be rendered
     * above 'y')
     */
    struct {
        int x;
        int y;
    } pen = {.x = 25, .y = 50};
    /* Glyphs will be rendered in white */
    pixman_image_t *color = pixman_image_create_solid_fill(
        &amp;(struct pixman_color_t){
            .red = 0xffff,
            .green = 0xffff,
            .blue = 0xffff,
            .alpha = 0xffff,
        });
    for (size_t i = 0; i &lt; sizeof(hello) / sizeof(hello[0]) - 1; i++) {
        const struct fcft_glyph *glyph = fcft_codepoint_rasterize(
            font, hello[i], FCFT_SUBPIXEL_DEFAULT);
        if (glyph == NULL)
            continue;
        /* Kerning */
        long x_kern = 0;
        if (i &gt; 0) {
            fcft_kerning(font, hello[i - 1], hello[i], &amp;x_kern, NULL);
        pen.x += x_kern;
        if (glyph-&gt;is_color_glyph) {
            /* Glyph is a pre-rendered image; typically a color emoji */
            pixman_image_composite32(
                PIXMAP_OP_OVER, glyph-&gt;pix, NULL, canvas, 0, 0, 0, 0,
                pen.x + glyph-&gt;x, pen.y + font-&gt;ascent - glyph-&gt;y,
                glyph-&gt;width, glyph-&gt;height);
        }
        else {
            /* Glyph is an alpha mask */
            pixman_image_composite32(
                PIXMAN_OP_OVER, color, glyph-&gt;pix, canvas, 0, 0, 0, 0,
                pen.x + glyph-&gt;x, pen.y + font-&gt;ascent - glyph-&gt;y,
                glyph-&gt;width, glyph-&gt;height);
        }
        /* Advance pen position */
        pen.x += glyph-&gt;advance.x;
    }
    pixman_image_unref(src);
    fcft_destroy(font);
    return EXIT_SUCCESS;
}</pre> <h2>SEE ALSO</h2>
<p><b>fcft_from_name</b>(), <b>fcft_clone</b>(), <b>fcft_destroy</b>(), <b>fcft_codepoint_rasterize</b>(), <b>fcft_kerning</b>(), <b>fcft_font_options_create</b>(), <b>fcft_font_options_destroy</b>()</p>
