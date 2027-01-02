---
title: "PS_symbol(3)"
name: "ps_symbol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_symbol/"
description: "PS_symbol – Output glyph at a certain position in the font encoding vector"
---

<p>PS_symbol – Output glyph at a certain position in the font encoding vector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_symbol(PSDoc *psdoc, unsigned char c)</code></pre><h2>DESCRIPTION</h2>
<p>Output the glyph at position <b>c</b> in the font encoding vector of the current font. The font encoding for a font can be set when loading the font with <b>PS_findfont()</b>.</p> <h2>SEE ALSO</h2>
<p>PS_glyph_show(3), PS_findfont(3), PS_symbol_width(3), PS_symbol_name(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
