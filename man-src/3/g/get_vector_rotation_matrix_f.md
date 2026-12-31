---

title: "get_vector_rotation_matrix_f(3)"
name: "get_vector_rotation_matrix_f"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_vector_rotation_matrix_f/"
description: "get_vector_rotation_matrix, get_vector_rotation_matrix_f – Constructs X, Y, Z rotation matrices with an angle. Allegro game programming library."
---

<p>get_vector_rotation_matrix, get_vector_rotation_matrix_f – Constructs X, Y, Z rotation matrices with an angle. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_vector_rotation_matrix(MATRIX *m, fixed x, y, z, fixed a);
void get_vector_rotation_matrix_f(MATRIX_f *m, float x, y, z, float a);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a transformation matrix which will rotate points around the specified x,y,z vector by the specified angle (given in binary, 256 degrees to a circle format).</p>
 <h2>SEE ALSO</h2>
<p><b>apply_matrix</b>(3alleg4), <b>get_rotation_matrix</b>(3alleg4), <b>get_align_matrix</b>(3alleg4), <b>excamera</b>(3alleg4)</p>
