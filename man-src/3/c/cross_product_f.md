---

title: "cross_product_f(3)"
name: "cross_product_f"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cross_product_f/"
description: "cross_product, cross_product_f – Calculates the cross product. Allegro game programming library."
---

<p>cross_product, cross_product_f – Calculates the cross product. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void cross_product(fixed x1, y1, z1, x2, y2, z2, *xout, *yout, *zout);
void cross_product_f(float x1, y1, z1, x2, y2, z2, *xout, *yout, *zout);</code></pre><h2>DESCRIPTION</h2>
<p>Calculates the cross product (x1, y1, z1) x (x2, y2, z2), storing the result in (*xout, *yout, *zout). The cross product is perpendicular to both of the input vectors, so it can be used to generate polygon normals.</p>
 <h2>SEE ALSO</h2>
<p><b>dot_product</b>(3alleg4), <b>polygon_z_normal</b>(3alleg4), <b>normalize_vector</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
