---
title: "fcmatrixshear(3)"
name: "fcmatrixshear"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcmatrixshear/"
description: "FcMatrixShear – Shear a matrix"
---

<p>FcMatrixShear – Shear a matrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcMatrixShear (FcMatrix *matrix, double sh, double sv);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcMatrixShare</b> shears <i>matrix</i> horizontally by <i>sh</i> and vertically by <i>sv</i>. This is done by multiplying by the matrix:</p>

<pre>  1  sh
  sv  1</pre>
