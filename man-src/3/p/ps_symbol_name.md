---
title: "PS_symbol_name(3)"
name: "ps_symbol_name"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_symbol_name/"
description: "PS_symbol_name – Get name of a glyph"
---

<p>PS_symbol_name – Get name of a glyph</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_symbol_name(PSDoc *psdoc, unsigned char c, int fontid, char *name, int size)</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the name of a glyph which is at position <b>c</b> in the font encoding vector. The font encoding for a font can be set when loading the font with <b>PS_findfont()</b>.</p>
<p><b>fontid</b> is optional and can be set to zero. In such a case the current font will be used.</p>
<p>The name will be copied into the memory area pointed by <b>name</b>. Not more than <b>size</b> 			bytes will be copied.</p>  <h2>SEE ALSO</h2>
<p>PS_findfont(3), PS_symbol(3), PS_symbol_width(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann ;uwe@steinmann.cx.</p>
