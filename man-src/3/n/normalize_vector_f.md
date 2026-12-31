---
title: "normalize_vector_f(3)"
name: "normalize_vector_f"
section: "3"
letter: "n"
url: "/docs/linux/man/3-normalize_vector_f/"
description: "normalize_vector, normalize_vector_f – Converts the vector to a unit vector. Allegro game programming library."
---

<p>normalize_vector, normalize_vector_f – Converts the vector to a unit vector. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void normalize_vector(fixed *x, fixed *y, fixed *z);
void normalize_vector_f(float *x, float *y, float *z);</code></pre><h2>DESCRIPTION</h2>
<p>Converts the vector (*x, *y, *z) to a unit vector. This points in the same direction as the original vector, but has a length of one.</p>
 <h2>SEE ALSO</h2>
<p><b>vector_length</b>(3alleg4), <b>dot_product</b>(3alleg4), <b>cross_product</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
