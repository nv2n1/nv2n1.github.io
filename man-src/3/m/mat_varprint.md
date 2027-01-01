---
title: "Mat_VarPrint(3)"
name: "mat_varprint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varprint/"
description: "Mat_VarPrint – Prints the information of a MAT variable to stdout."
---

<p><code>Mat_VarPrint</code> – Prints the information of a MAT variable to stdout.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
void
Mat_VarPrint(const matvar_t *matvar, int printdata);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarPrint</code>() function prints the information of a MAT variable <var>matvar</var> to stdout. If <var>printdata</var> is set to non-zero the data of the variable also is printed.</p>
