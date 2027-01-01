---
title: "Mat_GetDir(3)"
name: "mat_getdir"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_getdir/"
description: "Mat_GetDir – Returns a list of the variable names of a MATLAB MAT file given a MAT file structure"
---

<p><code>Mat_GetDir</code> – Returns a list of the variable names of a MATLAB MAT file given a MAT file structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
char * const *
Mat_GetDir(mat_t *matfp, size_t *n);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_GetDir</code>() function returns a list of the variable names of a MATLAB MAT file given the MAT file structure. The output argument <var>n</var> holds the number of variables of the MATLAB MAT file.</p> <h2>RETURN VALUES</h2>
<p>The function returns a read-only list of the variable names of a MATLAB MAT file.</p>
