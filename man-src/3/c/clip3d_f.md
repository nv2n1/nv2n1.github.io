---

title: "clip3d_f(3)"
name: "clip3d_f"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clip3d_f/"
description: "clip3d_f – Clips the polygon given in vtx using floating point math, Allegro game programming library."
---

<p>clip3d_f – Clips the polygon given in vtx using floating point math, Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int clip3d_f(int type, float min_z, float max_z, int vc, const V3D_f *vtx[], V3D_f *vout[], V3D_f *vtmp[], int out[]);</code></pre><h2>DESCRIPTION</h2>
<p>Clips the polygon given in `vtx'. The number of vertices is `vc', the result goes in `vout', and `vtmp' and `out' are needed for internal purposes. The pointers in `vtx', `vout' and `vtmp' must point to valid V3D_f structures.</p>
<p>As additional vertices may appear in the process of clipping, so the size of `vout', `vtmp' and `out' should be at least vc * (1.5 ^ n), where `n' is the number of clipping planes (5 or 6), and `^' denotes &quot;to the power of&quot;.</p>
<p>The frustum (viewing volume) is defined by -z&lt;x&lt;z, -z&lt;y&lt;z, 0&lt;min_z&lt;z&lt;max_z. If max_z&lt;=min_z, the z&lt;max_z clipping is not done. As you can see, clipping is done in the camera space, with perspective in mind, so this routine should be called after you apply the camera matrix, but before the perspective projection. The routine will correctly interpolate u, v, and c in the vertex structure. However, no provision is made for high/truecolor GCOL.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of vertices after clipping is done.</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>clip3d</b>(3alleg4), <b>excamera</b>(3alleg4), <b>exscn3d</b>(3alleg4)</p>
