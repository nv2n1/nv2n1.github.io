---
title: "Mat_VarGetSize(3)"
name: "mat_vargetsize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_vargetsize/"
description: "Mat_VarGetSize – Calculates the size of a MAT variable in bytes."
---

<p><code>Mat_VarGetSize</code> – Calculates the size of a MAT variable in bytes.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
size_t
Mat_VarGetSize(const matvar_t *matvar);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarGetSize</code>() function calculates the size of a MAT variable <var>matvar</var> in bytes similar to the MATLAB whos command.</p> <h2>RETURN VALUES</h2>
<p>The function returns the number of bytes.</p>
