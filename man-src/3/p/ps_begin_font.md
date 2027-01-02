---
title: "PS_begin_font(3)"
name: "ps_begin_font"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_begin_font/"
description: "PS_begin_font – Starts a new Type3 font"
---

<p>PS_begin_font – Starts a new Type3 font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_begin_font(PSDoc *psdoc, const char *fontname, int reserverd, double a, double b, double c, double d, double e, double f, const char *optlist)</code></pre><h2>DESCRIPTION</h2>
<p>PostScript supports various kinds of fonts. Type3 fonts are fonts whose glyphs are created with a subset of regular PostScript commands. This function starts a new Type3 font embedded into the document which must be closed with <b>PS_end_font</b>. Each glyph is created with consecutive calls of <b>PS_end_glyph</b> and <b>PS_end_glyph</b>. Once the new font is created, it can be used like any other font loaded with <b>PS_findfont</b>. The passed floating point numbers are used to set the font matrix. <b>a</b> and <b>d</b> are usually set to 0.001. The remaining numbers can be left zero.</p>
<p>Each call of <b>PS_begin_font</b> must be accompanied by a call to <b>PS_end_pattern(3)</b>.</p>
<p><b>PS_begin_font</b> has been introduced in version 0.4.0 of pslib.</p> <h2>RETURN VALUE</h2>
<p>Returns identifier of the font or zero in case of an error. The identifier is a positiv number greater 0.</p> <h2>SEE ALSO</h2>
<p>PS_end_font(3), PS_begin_glyph(3), PS_end_glyph(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
