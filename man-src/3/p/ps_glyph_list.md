---
title: "PS_glyph_list(3)"
name: "ps_glyph_list"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_glyph_list/"
description: "PS_glyph_list – Returns list of glyph names in font"
---

<p>PS_glyph_list – Returns list of glyph names in font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
char ** PS_glyph_list(PSDoc *psdoc, int fontid, char ***glyphlist, int *len)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the list of glyphs names available in the current font or the font with the passed <b>fontid</b>. The function allocates memory for the array of glyph names which must be freed by the calling application with <b>PS_free_glyph_list(3)</b>. The list of glyphs has <b>len</b> entries and is of no particular order.</p>

<p><b>PS_glyph_list</b> has been introduced in version 0.4.0 of pslib.</p> <h2>SEE ALSO</h2>
<p>PS_free_glyph_list(3), PS_glyph_show(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
