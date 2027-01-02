---
title: "PS_symbol_width(3)"
name: "ps_symbol_width"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_symbol_width/"
description: "PS_symbol_width – Get width of a glyph"
---

<p>PS_symbol_width – Get width of a glyph</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
float PS_symbol_width(PSDoc *psdoc, unsigned char c, int fontid, float size)</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the width of a glyph which is at position <b>c</b> in the font encoding vector. The font encoding for a font can be set when loading the font with <b>PS_findfont()</b>.</p>
<p><b>fontid</b> and <b>size</b> are optional and can be set to zero. In such a case the current font and size will be used.</p> <h2>RETURN VALUE</h2>
<p>The width of the symbol in points.</p> <h2>SEE ALSO</h2>
<p>PS_findfont(3), PS_symbol(3), PS_symbol_name(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
