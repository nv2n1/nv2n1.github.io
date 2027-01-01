---
title: "Mat_GetFileAccessMode(3)"
name: "mat_getfileaccessmode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_getfileaccessmode/"
description: "Mat_GetFileAccessMode – Returns the file access mode of a MATLAB MAT file given a MAT file structure."
---

<p><code>Mat_GetFileAccessMode</code> – Returns the file access mode of a MATLAB MAT file given a MAT file structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
enum mat_acc
Mat_GetFileAccessMode(const mat_t *matfp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_GetFileAccessMode</code>() function returns the file access mode of the MATLAB MAT file given by the MAT file structure.</p> <h2>RETURN VALUES</h2>
<p>The return value is one of the following:</p>
<ul> <li><code>MAT_ACC_RDONLY</code> if the file is opened with read-only access or not opened at all.</li> <li><code>MAT_ACC_RDWR</code> if the file is opened with read/write access.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_createver/">Mat_CreateVer</a>(3), <a href="/docs/linux/man/3-mat_open/">Mat_Open</a>(3), <a href="/docs/linux/man/3-mat_getfilename/">Mat_GetFilename</a>(3), Mat_GetHeader(3)</p>
