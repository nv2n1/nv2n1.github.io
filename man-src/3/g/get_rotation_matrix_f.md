---

title: "get_rotation_matrix_f(3)"
name: "get_rotation_matrix_f"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_rotation_matrix_f/"
description: "get_rotation_matrix, get_rotation_matrix_f – Constructs X, Y, Z rotation matrices. Allegro game programming library."
---

<p>get_rotation_matrix, get_rotation_matrix_f – Constructs X, Y, Z rotation matrices. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_rotation_matrix(MATRIX *m, fixed x, fixed y, fixed z);
void get_rotation_matrix_f(MATRIX_f *m, float x, float y, float z);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a transformation matrix which will rotate points around all three axes by the specified amounts (given in binary, 256 degrees to a circle format). The direction of rotation can simply be found out with the right-hand rule: Point the dumb of your right hand towards the origin along the axis of rotation, and the fingers will curl in the positive direction of rotation. E.g. if you rotate around the y axis, and look at the scene from above, a positive angle will rotate in clockwise direction.</p>
 <h2>SEE ALSO</h2>
<p><b>apply_matrix</b>(3alleg4), <b>get_transformation_matrix</b>(3alleg4), <b>get_vector_rotation_matrix</b>(3alleg4), <b>get_x_rotate_matrix</b>(3alleg4), <b>get_y_rotate_matrix</b>(3alleg4), <b>get_z_rotate_matrix</b>(3alleg4), <b>get_align_matrix</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>exquat</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
