---
title: "render_scene(3)"
name: "render_scene"
section: "3"
letter: "r"
url: "/docs/linux/man/3-render_scene/"
description: "render_scene – Renders all the queued scene polygons. Allegro game programming library."
---

<p>render_scene – Renders all the queued scene polygons. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void render_scene();</code></pre><h2>DESCRIPTION</h2>
<p>Renders all the specified scene_polygon3d()'s on the bitmap passed to clear_scene(). Rendering is done one scanline at a time, with no pixel being processed more than once.</p>
<p>Note that between clear_scene() and render_scene() you shouldn't change the clip rectangle of the destination bitmap. For speed reasons, you should set the clip rectangle to the minimum.</p>
<p>Note also that all the textures passed to scene_polygon3d() are stored as pointers only and actually used in render_scene().</p>
 <h2>SEE ALSO</h2>
<p><b>create_scene</b>(3alleg4), <b>clear_scene</b>(3alleg4), <b>destroy_scene</b>(3alleg4), <b>scene_gap</b>(3alleg4), <b>scene_polygon3d</b>(3alleg4), <b>exscn3d</b>(3alleg4)</p>
