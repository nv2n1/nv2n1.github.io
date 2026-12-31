---
title: "mat_getversion(3)"
name: "mat_getversion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_getversion/"
description: "Mat_GetVersion – Returns the version of a MATLAB MAT file given a MAT file structure."
---

<p><code>Mat_GetVersion</code> – Returns the version of a MATLAB MAT file given a MAT file structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
enum mat_ft
Mat_GetVersion(const mat_t *matfp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_GetVersion</code>() function returns the version of the MATLAB MAT file given by the MAT file structure.</p> <h2>RETURN VALUES</h2>
<p>The return value is one of the following:</p>
<ul> <li><code>MAT_FT_MAT4</code> if the file is a version 4 MAT file.</li> <li><code>MAT_FT_MAT5</code> if the file is a version 5 MAT file.</li> <li><code>MAT_FT_MAT73</code> if the file is an HDF5 MAT file.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_createver/">Mat_CreateVer</a>(3), <a href="/docs/linux/man/3-mat_open/">Mat_Open</a>(3), Mat_GetFileAccessMode(3), <a href="/docs/linux/man/3-mat_getfilename/">Mat_GetFilename</a>(3), Mat_GetHeader(3)</p>
