---
title: "matrix_to_quat(3)"
name: "matrix_to_quat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-matrix_to_quat/"
description: "matrix_to_quat – Constructs a quaternion from a rotation matrix. Allegro game programming library."
---

<p>matrix_to_quat – Constructs a quaternion from a rotation matrix. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void matrix_to_quat(const MATRIX_f *m, QUAT *q);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a quaternion from a rotation matrix. Translation is discarded during the conversion. Use get_align_matrix_f() if the matrix is not orthonormalized, because strange things may happen otherwise.</p>
