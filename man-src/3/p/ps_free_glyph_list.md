---
title: "PS_free_glyph_list(3)"
name: "ps_free_glyph_list"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_free_glyph_list/"
description: "PS_free_glyph_list – Frees memory allocated for glyph list"
---

<p>PS_free_glyph_list – Frees memory allocated for glyph list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_free_glyph_list(PSDoc *psdoc, char **glyphlist, int len)</code></pre><h2>DESCRIPTION</h2>
<p>Frees the memory allocated for the list of glyph names as returned by PS_glyph_list(3).</p>
<p><b>PS_free_glyph_list</b> has been introduced in version 0.4.0 of pslib.</p> <h2>SEE ALSO</h2>
<p>PS_glyph_list(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
