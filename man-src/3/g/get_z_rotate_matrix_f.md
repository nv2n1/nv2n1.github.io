---

title: "get_z_rotate_matrix_f(3)"
name: "get_z_rotate_matrix_f"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_z_rotate_matrix_f/"
description: "get_z_rotate_matrix, get_z_rotate_matrix_f – Construct Z axis rotation matrices. Allegro game programming library."
---

<p>get_z_rotate_matrix, get_z_rotate_matrix_f – Construct Z axis rotation matrices. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_z_rotate_matrix(MATRIX *m, fixed r);
void get_z_rotate_matrix_f(MATRIX_f *m, float r);</code></pre><h2>DESCRIPTION</h2>
<p>Construct Z axis rotation matrices, storing them in m. When applied to a point, these matrices will rotate it about the Z axis by the specified angle (given in binary, 256 degrees to a circle format).</p>
 <h2>SEE ALSO</h2>
<p><b>apply_matrix</b>(3alleg4), <b>get_rotation_matrix</b>(3alleg4), <b>get_x_rotate_matrix</b>(3alleg4), <b>get_y_rotate_matrix</b>(3alleg4)</p>
