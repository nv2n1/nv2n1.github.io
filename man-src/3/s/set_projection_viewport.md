---
title: "set_projection_viewport(3)"
name: "set_projection_viewport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_projection_viewport/"
description: "set_projection_viewport – Sets the viewport used to scale the output of persp_project(). Allegro game programming library."
---

<p>set_projection_viewport – Sets the viewport used to scale the output of persp_project(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_projection_viewport(int x, int y, int w, int h);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the viewport used to scale the output of the persp_project() function. Pass the dimensions of the screen area you want to draw onto, which will typically be 0, 0, SCREEN_W, and SCREEN_H. Also don't forget to pass an appropriate aspect ratio to get_camera_matrix later. The width and height you specify here will determine how big your viewport is in 3d space. So if an object in your 3D space is w units wide, it will fill the complete screen when you run into it (i.e., if it has a distance of 1.0 after the camera matrix was applied. The fov and aspect-ratio parameters to get_camera_matrix also apply some scaling though, so this isn't always completely true). If you pass -1/-1/2/2 as parameters, no extra scaling will be performed by the projection.</p>
 <h2>SEE ALSO</h2>
<p><b>persp_project</b>(3alleg4), <b>get_camera_matrix</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>excamera</b>(3alleg4), <b>exquat</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exstars</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
