---
title: "matrix_f(3)"
name: "matrix_f"
section: "3"
letter: "m"
url: "/docs/linux/man/3-matrix_f/"
description: "MATRIX_f – Floating point matrix structure. Allegro game programming library."
---

<p>MATRIX_f – Floating point matrix structure. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct MATRIX_f</code></pre><h2>DESCRIPTION</h2>
<pre>   float v[3][3];           - 3x3 scaling and rotation component
   float t[3];              - x/y/z translation component
   </pre>
<p>Floating point matrix structure. Read chapter &quot;3D math routines&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>MATRIX</b>(3alleg4), <b>excamera</b>(3alleg4), <b>exquat</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
