---

title: "get_transformation_matrix(3)"
name: "get_transformation_matrix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_transformation_matrix/"
description: "get_transformation_matrix – Constructs X, Y, Z rotation matrices with an angle and scaling. Allegro game programming library."
---

<p>get_transformation_matrix – Constructs X, Y, Z rotation matrices with an angle and scaling. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_transformation_matrix(MATRIX *m, fixed scale, fixed xrot, yrot, zrot, x, y, z);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a transformation matrix which will rotate points around all three axes by the specified amounts (given in binary, 256 degrees to a circle format), scale the result by the specified amount (pass 1 for no change of scale), and then translate to the requested x, y, z position.</p>
 <h2>SEE ALSO</h2>
<p><b>apply_matrix</b>(3alleg4), <b>get_rotation_matrix</b>(3alleg4), <b>get_scaling_matrix</b>(3alleg4), <b>get_translation_matrix</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
