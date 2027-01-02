---
title: "PS_glyph_show(3)"
name: "ps_glyph_show"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_glyph_show/"
description: "PS_glyph_show – Output glyph by name"
---

<p>PS_glyph_show – Output glyph by name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_glyph_show(PSDoc *psdoc, const char *glyphname)</code></pre><h2>DESCRIPTION</h2>
<p>Output the glyph with the name <b>glyphname</b>. This function is similar to <b>PS_symbol(3)</b> but does not take the current font encoding vector into account. It is useful in cases where an abitrary glyph, not accessible through the font encoding vector, shall be output.</p>
<p><b>PS_glyph_show</b> has been introduced in version 0.4.0 of pslib.</p> <h2>SEE ALSO</h2>
<p>PS_symbol(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
