---
title: "mat_getfilename(3)"
name: "mat_getfilename"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_getfilename/"
description: "Mat_GetFilename – Returns the filename of a MATLAB MAT file given a MAT file structure."
---

<p><code>Mat_GetFilename</code> – Returns the filename of a MATLAB MAT file given a MAT file structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
const char *
Mat_GetFilename(const mat_t *matfp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_GetFilename</code>() function returns the filename of the MATLAB MAT file given by the MAT file structure.</p> <h2>RETURN VALUES</h2>
<p>The function returns the read-only filename of the opened MATLAB MAT file.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_createver/">Mat_CreateVer</a>(3), <a href="/docs/linux/man/3-mat_open/">Mat_Open</a>(3), Mat_GetFileAccessMode(3), Mat_GetHeader(3), <a href="/docs/linux/man/3-mat_getversion/">Mat_GetVersion</a>(3)</p>
