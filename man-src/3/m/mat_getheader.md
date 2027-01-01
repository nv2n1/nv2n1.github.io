---
title: "Mat_GetHeader(3)"
name: "mat_getheader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_getheader/"
description: "Mat_GetHeader – Returns the header of a MATLAB MAT file given a MAT file structure."
---

<p><code>Mat_GetHeader</code> – Returns the header of a MATLAB MAT file given a MAT file structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
const char *
Mat_GetHeader(const mat_t *matfp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_GetHeader</code>() function returns the header of the MATLAB MAT file given by the MAT file structure.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_createver/">Mat_CreateVer</a>(3), <a href="/docs/linux/man/3-mat_open/">Mat_Open</a>(3), Mat_GetFileAccessMode(3), <a href="/docs/linux/man/3-mat_getfilename/">Mat_GetFilename</a>(3), <a href="/docs/linux/man/3-mat_getversion/">Mat_GetVersion</a>(3)</p>
