---
title: "matrix(3)"
name: "matrix"
section: "3"
letter: "m"
url: "/docs/linux/man/3-matrix/"
description: "MATRIX – Fixed point matrix structure. Allegro game programming library."
---

<p>MATRIX – Fixed point matrix structure. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct MATRIX</code></pre><h2>DESCRIPTION</h2>
<pre>   fixed v[3][3];           - 3x3 scaling and rotation component
   fixed t[3];              - x/y/z translation component
   </pre>
<p>Fixed point matrix structure. Read chapter &quot;3D math routines&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>MATRIX_f</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
