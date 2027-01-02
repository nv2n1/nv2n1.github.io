---
title: "PS_begin_glyph(3)"
name: "ps_begin_glyph"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_begin_glyph/"
description: "PS_begin_glyph – Starts a new glyph in a Type3 font"
---

<p>PS_begin_glyph – Starts a new glyph in a Type3 font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_begin_glyph(PSDoc *psdoc, const char *glyphname, double wx, double llx, double lly, double urx, double ury)</code></pre><h2>DESCRIPTION</h2>
<p>Starts a new glyph within a Type3 font. The glyph itself can be created with a subset of the regular drawing functions like <b>PS_lineto(3)</b>. The <b>glyphname</b> 			is abitrary but usually something found in the input encoding vector to be accessible by <b>PS_show(3)</b>.</p>
<p>The floating point paramters describe the widht and the lower left and upper right corner of the bounding box surrounding the glyph.</p>
<p>Each call of <b>PS_begin_glyph</b> must be accompanied by a call to <b>PS_end_glyph(3)</b>.</p>
<p><b>PS_begin_glyph</b> has been introduced in version 0.4.0 of pslib.</p> <h2>SEE ALSO</h2>
<p>PS_end_glyph(3), PS_begin_font(3), PS_end_font(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
