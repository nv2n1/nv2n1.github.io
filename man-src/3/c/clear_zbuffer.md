---

title: "clear_zbuffer(3)"
name: "clear_zbuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clear_zbuffer/"
description: "clear_zbuffer – Writes a depth value into the given Z-buffer. Allegro game programming library."
---

<p>clear_zbuffer – Writes a depth value into the given Z-buffer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void clear_zbuffer(ZBUFFER *zbuf, float z);</code></pre><h2>DESCRIPTION</h2>
<p>Writes z into the given Z-buffer (0 means far away). This function should be used to initialize the Z-buffer before each frame. Actually, low-level routines compare depth of the current pixel with 1/z: for example, if you want to clip polygons farther than 10, you must call clear_zbuffer(zbuf, 0.1).</p>
 <h2>SEE ALSO</h2>
<p><b>create_zbuffer</b>(3alleg4), <b>set_zbuffer</b>(3alleg4), <b>destroy_zbuffer</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
