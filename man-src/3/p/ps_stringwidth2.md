---
title: "PS_stringwidth2(3)"
name: "ps_stringwidth2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_stringwidth2/"
description: "PS_stringwidth2 – Gets width of a string"
---

<p>PS_stringwidth2 – Gets width of a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
float PS_stringwidth2(PSDoc *psdoc, const char *text, int len, int fontid, float size)</code></pre><h2>DESCRIPTION</h2>
<p>Calculates the width of a string in points if it was output in the given font and font size. The function will not consider more than <b>len</b> characters. This function needs an Adobe font metrics file to calculate the precise width. If kerning is turned on, it will be taken into account.</p> <h2>RETURN VALUE</h2>
<p>Width of a string in points.</p> <h2>SEE ALSO</h2>
<p>PS_stringwidth(3), PS_string_geometry(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
