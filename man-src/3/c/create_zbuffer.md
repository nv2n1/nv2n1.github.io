---

title: "create_zbuffer(3)"
name: "create_zbuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_zbuffer/"
description: "create_zbuffer – Creates a Z-buffer for a bitmap. Allegro game programming library."
---

<p>create_zbuffer – Creates a Z-buffer for a bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
ZBUFFER *create_zbuffer(BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a Z-buffer using the size of the BITMAP you are planning to draw on. Several Z-buffers can be defined but only one can be used at the same time, so you must call set_zbuffer() to make this Z-buffer active.</p> <h2>RETURN VALUE</h2>
<p>Returns the pointer to the ZBUFFER or NULL if there was an error. Remember to destroy the ZBUFFER once you are done with it, to avoid having memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>create_sub_zbuffer</b>(3alleg4), <b>set_zbuffer</b>(3alleg4), <b>clear_zbuffer</b>(3alleg4), <b>destroy_zbuffer</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
