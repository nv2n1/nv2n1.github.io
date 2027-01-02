---
title: "fcft_set_emoji_presentation(3)"
name: "fcft_set_emoji_presentation"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_set_emoji_presentation/"
description: "fcft_set_emoji_presentation – configures the default emoji presentation"
---

<p>fcft_set_emoji_presentation – configures the default emoji presentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>bool fcft_set_emoji_presentation(struct fcft_font *font,</p><pre><code>enum fcft_emoji_presentation presentation);</code></pre><h2>DESCRIPTION</h2>
<p>Mote: this function is deprecated and will be removed in the next major release.</p>
<p><b>fcft_set_emoji_presentation</b>() configures the default presentation style to use with emojis with both a text presentation, and an emoji presentation style.</p>
<p>These emojis can be followed by an (invisible) variation selector. When they are not followed by a selector, the implementation must choose a style.</p>
<p>One example of such an emoji is U+263A - WHITE SMILING FACE:</p>

<ul> <li>unqualified: ☺</li> <li>text: ☺︎</li> <li>emoji: ☺️</li>
</ul>
<p>The Unicode standard defines the default presentation styles, and this is what fcft defaults to.</p>
<p>However, in some cases, the application may want to always use either the text style, or the emoji style.</p>
<p>This is what <b>fcft_set_emoji_presentation</b>() is for. Possible values for <i>presentation</i> are:</p>

<ul> <li><b>FCFT_EMOJI_PRESENTATION_DEFAULT</b></li> <li><b>FCFT_EMOJI_PRESENTATION_TEXT</b></li> <li><b>FCFT_EMOJI_PRESENTATION_EMOJI</b></li>
</ul>
<p>To re-iterate; this setting affects emoji's without an explicit variation selector. In other words, it overrides the <b>default</b> presentation style.</p>
<p><b>FCFT_EMOJI_PRESENTATION_DEFAULT</b> is the default, and causes fcft to use the default presentation as defined by Unicode.</p>
<p><b>FCFT_EMOJI_PRESENTATION_TEXT</b> forces all multi-presentation style emojis to be rendered in their text presentation style.</p>
<p><b>FCFT_EMOJI_PRESENTATION_EMOJI</b> forces all multi-presentation style emojis to be rendered in their emoji presentation style.</p>
<p>This function does <b>not</b> clear the glyph caches and should therefore be called before rasterizing any glyphs.</p> <h2>SEE ALSO</h2>
<p><b>fcft_rasterize_char_utf32</b>(), <b>fcft_rasterize_grapheme_utf32</b>(), <b>fcft_rasterize_text_run_utf32</b>()</p>
