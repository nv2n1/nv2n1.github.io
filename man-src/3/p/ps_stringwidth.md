---
title: "PS_stringwidth(3)"
name: "ps_stringwidth"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_stringwidth/"
description: "PS_stringwidth – Get width of a string"
---

<p>PS_stringwidth – Get width of a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
float PS_stringwidth(PSDoc *psdoc, const char *text, int fontid, float size)</code></pre><h2>DESCRIPTION</h2>
<p>Calculates the width of a string in points if it was output in the given font and font size. This function needs an Adobe font metrics file to calculate the precise width. If kerning is turned on, it will be taken into account.</p> <h2>RETURN VALUE</h2>
<p>Width of a string in points.</p> <h2>SEE ALSO</h2>
<p>PS_stringwidth2(3), PS_string_geometry(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
