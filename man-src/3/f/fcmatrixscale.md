---
title: "fcmatrixscale(3)"
name: "fcmatrixscale"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcmatrixscale/"
description: "FcMatrixScale – Scale a matrix"
---

<p>FcMatrixScale – Scale a matrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcMatrixScale (FcMatrix *matrix, double sx, double dy);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcMatrixScale</b> multiplies <i>matrix</i> x values by <i>sx</i> and y values by <i>dy</i>. This is done by multiplying by the matrix:</p>

<pre>   sx  0
   0   dy</pre>
