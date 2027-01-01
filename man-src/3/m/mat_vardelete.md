---
title: "Mat_VarDelete(3)"
name: "mat_vardelete"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_vardelete/"
description: "Mat_VarDelete – Deletes a MAT variable from a file."
---

<p><code>Mat_VarDelete</code> – Deletes a MAT variable from a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
int
Mat_VarDelete(mat_t *matfp, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarDelete</code>() function deletes the MAT variable <var>name</var> from the MAT file given by MAT file structure <var>matfp</var>.</p> <h2>RETURN VALUES</h2>
<p>The function returns 0 on success. Otherwise, an error value is returned.</p>
