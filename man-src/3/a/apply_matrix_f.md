---

title: "apply_matrix_f(3)"
name: "apply_matrix_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apply_matrix_f/"
description: "apply_matrix, apply_matrix_f – Multiplies a point by a transformation matrix. Allegro game programming library."
---

<p>apply_matrix, apply_matrix_f – Multiplies a point by a transformation matrix. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void apply_matrix(const MATRIX *m, fixed x, y, z, *xout, *yout, *zout);
void apply_matrix_f(const MATRIX_f *m, float x, y, z, *xout, *yout, *zout);</code></pre><h2>DESCRIPTION</h2>
<p>Multiplies the point (x, y, z) by the transformation matrix m, storing the result in (*xout, *yout, *zout).</p>
 <h2>SEE ALSO</h2>
<p><b>matrix_mul</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
