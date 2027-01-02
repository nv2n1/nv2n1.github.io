---
title: "PS_add_ligature(3)"
name: "ps_add_ligature"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_add_ligature/"
description: "PS_add_ligature – Add new ligature to font"
---

<p>PS_add_ligature – Add new ligature to font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_add_ligature(PSDoc *psdoc, int fontid, const char *glyphname1, const char *glyphname2, const char *glyphname3)</code></pre><h2>DESCRIPTION</h2>
<p>Adds a new ligature to an already loaded font. This function was mainly provided to add ligatures to Type3 fonts created with <b>PS_begin_font(3)</b>, but it can also be used for fonts loaded with <b>PS_findfont(3)</b>.</p>
<p><b>PS_add_ligature</b> has been introduced in version 0.4.0 of pslib.</p> <h2>SEE ALSO</h2>
<p>PS_add_kerning(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
