---
title: "PS_string_geometry(3)"
name: "ps_string_geometry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_string_geometry/"
description: "PS_string_geometry – Gets geometry of a string"
---

<p>PS_string_geometry – Gets geometry of a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
float PS_string_geometry(PSDoc *psdoc, const char *text, int len, int fontid, float size, float *dimension)</code></pre><h2>DESCRIPTION</h2>
<p>This function is identical to <b>PS_stringwidth2(3)</b> 			but has an extra parameter <b>dimension</b> which, if not NULL, will be used to return further dimensions of the string.</p>
<p><b>dimension[0]</b> contains the width as returned by the function. <b>dimension[1]</b> contains the maximum descender and <b>dimension[2]</b> the maximum ascender of the string.</p> <h2>RETURN VALUE</h2>
<p>Width of a string in points.</p> <h2>SEE ALSO</h2>
<p>PS_stringwidth(3), PS_stringwidth2(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
