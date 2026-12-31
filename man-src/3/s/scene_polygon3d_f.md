---

title: "scene_polygon3d_f(3)"
name: "scene_polygon3d_f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scene_polygon3d_f/"
description: "scene_polygon3d, scene_polygon3d_f – Puts a polygon in the scene rendering list. Allegro game programming library."
---

<p>scene_polygon3d, scene_polygon3d_f – Puts a polygon in the scene rendering list. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int scene_polygon3d(int type, BITMAP *texture, int vc, V3D *vtx[]);
int scene_polygon3d_f(int type, BITMAP *texture, int vc, V3D_f *vtx[]);</code></pre><h2>DESCRIPTION</h2>
<p>Puts a polygon in the rendering list. Nothing is really rendered at this moment. Should be called between clear_scene() and render_scene().</p>
<p>Arguments are the same as for polygon3d(), except the bitmap is missing. The one passed to clear_scene() will be used.</p>
<p>Unlike polygon3d(), the polygon may be concave or self-intersecting. Shapes that penetrate one another may look OK, but they are not really handled by this code.</p>
<p>Note that the texture is stored as a pointer only, and you should keep the actual bitmap around until render_scene(), where it is used.</p>
<p>Since the FLAT style is implemented with the low-level hline() function, the FLAT style is subject to DRAW_MODEs. All these modes are valid. Along with the polygon, this mode will be stored for the rendering moment, and also all the other related variables (color_map pointer, pattern pointer, anchor, blender values).</p>
<p>The settings of the CPU_MMX and CPU_3DNOW flags of the cpu_capabilities global variable on entry in this routine affect the choice of low-level asm routine that will be used by render_scene() for this polygon.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success, or a negative number if it won't be rendered for lack of a rendering routine.</p>
 <h2>SEE ALSO</h2>
<p><b>create_scene</b>(3alleg4), <b>clear_scene</b>(3alleg4), <b>render_scene</b>(3alleg4), <b>destroy_scene</b>(3alleg4), <b>polygon3d</b>(3alleg4), <b>cpu_capabilities</b>(3alleg4), <b>exscn3d</b>(3alleg4)</p>
