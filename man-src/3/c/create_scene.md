---

title: "create_scene(3)"
name: "create_scene"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_scene/"
description: "create_scene – Allocates memory for a 3d scene. Allegro game programming library."
---

<p>create_scene – Allocates memory for a 3d scene. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int create_scene(int nedge, int npoly);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates memory for a scene, `nedge' and `npoly' are your estimates of how many edges and how many polygons you will render (you cannot get over the limit specified here). If you use same values in successive calls, the space will be reused (no new malloc()).</p>
<p>The memory allocated is a little less than 150 * (nedge + npoly) bytes.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success, or a negative number if allocations fail.</p>
 <h2>SEE ALSO</h2>
<p><b>scene_polygon3d</b>(3alleg4), <b>render_scene</b>(3alleg4), <b>clear_scene</b>(3alleg4), <b>destroy_scene</b>(3alleg4), <b>scene_gap</b>(3alleg4), <b>create_zbuffer</b>(3alleg4), <b>exscn3d</b>(3alleg4)</p>
