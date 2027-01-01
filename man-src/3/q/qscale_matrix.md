---
title: "qscale_matrix(3)"
name: "qscale_matrix"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qscale_matrix/"
description: "qscale_matrix, qscale_matrix_f – Optimised routine for scaling an already generated matrix. Allegro game programming library."
---

<p>qscale_matrix, qscale_matrix_f – Optimised routine for scaling an already generated matrix. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void qscale_matrix(MATRIX *m, fixed scale);
void qscale_matrix_f(MATRIX_f *m, float scale);</code></pre><h2>DESCRIPTION</h2>
<p>Optimised routine for scaling an already generated matrix: this simply adds in the scale factor, so there is no need to build two temporary matrices and then multiply them together.</p>
 <h2>SEE ALSO</h2>
<p><b>get_scaling_matrix</b>(3alleg4)</p>
