---
title: "fcft_font_options_create(3)"
name: "fcft_font_options_create"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_font_options_create/"
description: "fcft_font_options_create – instantiate a new font"
---

<p>fcft_font_options_create – instantiate a new font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;
struct fcft_font_options *fcft_font_options_create(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_font_options_create</b>() allocates a <b>struct fcft_font_options</b> object to be used with <b>fcft_from_name2</b>(3).</p>
<p>The returned object will be initialized with default values. Manually set struct members to override.</p>
<p>Note: you <b>must</b> use <b>fcft_font_options_create</b>() to allocate the <i>options</i> object; do <b>not</b> allocate it yourself, neither from the heap or on the stack. This is to ensure forward compatibility.</p>
 <pre>struct fcft_font_options {
    enum fcft_scaling_filter scaling_filter;
    enum fcft_emoji_presentation emoji_presentation;
    struct {
        bool srgb_decode;
        pixman_format_code_t format;
    } color_glyphs;
};</pre> <h2>SCALING FILTER</h2>
<p>Configures the filter the use when downscaling bitmap fonts (typically emoji fonts).</p>
<p>Possible values are:</p>

<ul> <li><b>FCFT_SCALING_FILTER_NONE</b></li> <li><b>FCFT_SCALING_FILTER_NEAREST</b></li> <li><b>FCFT_SCALING_FILTER_BILINEAR</b></li> <li><b>FCFT_SCALING_FILTER_IMPULSE</b></li> <li><b>FCFT_SCALING_FILTER_BOX</b></li> <li><b>FCFT_SCALING_FILTER_LINEAR</b></li> <li><b>FCFT_SCALING_FILTER_CUBIC</b></li> <li><b>FCFT_SCALING_FILTER_GAUSSIAN</b></li> <li><b>FCFT_SCALING_FILTER_LANCZOS2</b></li> <li><b>FCFT_SCALING_FILTER_LANCZOS3</b></li> <li><b>FCFT_SCALING_FILTER_LANCZOS3_STRETCHED</b></li>
</ul>
<p><b>FCFT_SCALING_FILTER_NONE</b> disables filtering.</p>
<p><b>FCFT_SCALING_FILTER_NEAREST</b> and <b>FCFT_SCALING_FILTER_BILINEAR</b> are traditional filters, with <i>nearest</i> being the fastest.</p>
<p>The rest are separable convolution filters.</p>
<p>The default is <b>FCFT_SCALING_FILTER_CUBIC</b>.</p> <h2>EMOJI PRESENTATION</h2>
<p><i>emoji_presentation</i> configures the default presentation style to use with emojis with both a text presentation, and an emoji presentation style.</p>
<p>These emojis can be followed by an (invisible) variation selector. When they are not followed by a selector, the implementation must choose a style.</p>
<p>One example of such an emoji is U+263A - WHITE SMILING FACE:</p>

<ul> <li>unqualified: ☺</li> <li>text: ☺</li> <li>emoji: ☺️</li>
</ul>
<p>The Unicode standard defines the default presentation styles, and this is what fcft defaults to.</p>
<p>However, in some cases, the application may want to always use either the text style, or the emoji style.</p>
<p>This is what <i>emoji_presentation</i> is for. Possible values are:</p>

<ul> <li><b>FCFT_EMOJI_PRESENTATION_DEFAULT</b></li> <li><b>FCFT_EMOJI_PRESENTATION_TEXT</b></li> <li><b>FCFT_EMOJI_PRESENTATION_EMOJI</b></li>
</ul>
<p>To re-iterate; this setting affects emoji's without an explicit variation selector. In other words, it overrides the <b>default</b> presentation style.</p>
<p><b>FCFT_EMOJI_PRESENTATION_DEFAULT</b> is the default, and causes fcft to use the default presentation as defined by Unicode.</p>
<p><b>FCFT_EMOJI_PRESENTATION_TEXT</b> forces all multi-presentation style emojis to be rendered in their text presentation style.</p>
<p><b>FCFT_EMOJI_PRESENTATION_EMOJI</b> forces all multi-presentation style emojis to be rendered in their emoji presentation style.</p> <h2>COLOR GLYPHS</h2>
<p><i>srgb_decode</i>: when true, the pixel data will be decoded from sRGB to linear space. When false (the default), the pixel data is used as is.</p>
<p><i>format</i> defines the pixman surface format to use for color glyphs. The default is <b>PIXMAN_a8r8g8b8</b>. One use is to enable higher color precision when <i>srgb_decode</i> is enabled, to avoid loss of precision when decoding from sRGB.</p> <h2>SEE ALSO</h2>
<p><b>fcft_from_name2</b>(), <b>fcft_font_options_destroy</b>()</p>
