---
title: "fcmatrixrotate(3)"
name: "fcmatrixrotate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcmatrixrotate/"
description: "FcMatrixRotate – Rotate a matrix"
---

<p>FcMatrixRotate – Rotate a matrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcMatrixRotate (FcMatrix *matrix, double cos, double sin);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcMatrixRotate</b> rotates <i>matrix</i> by the angle who's sine is <i>sin</i> and cosine is <i>cos</i>. This is done by multiplying by the matrix:</p>

<pre>  cos -sin
  sin  cos</pre>
