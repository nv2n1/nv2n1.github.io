---

title: "clip3d(3)"
name: "clip3d"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clip3d/"
description: "clip3d – Clips the polygon given in vtx using fixed point math. Allegro game programming library."
---

<p>clip3d – Clips the polygon given in vtx using fixed point math. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int clip3d(int type, fixed min_z, fixed max_z, int vc, const V3D *vtx[], V3D *vout[], V3D *vtmp[], int out[]);</code></pre><h2>DESCRIPTION</h2>
<p>Fixed point version of clip3d_f(). This function should be used with caution, due to the limited precision of fixed point arithmetic and high chance of rounding errors: the floating point code is better for most situations.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of vertices after clipping is done.</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>clip3d_f</b>(3alleg4)</p>
