---
title: "destroy_zbuffer(3)"
name: "destroy_zbuffer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy_zbuffer/"
description: "destroy_zbuffer – Destroys a Z-buffer. Allegro game programming library."
---

<p>destroy_zbuffer – Destroys a Z-buffer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void destroy_zbuffer(ZBUFFER *zbuf);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys the Z-buffer when you are finished with it. Use this to avoid memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>create_zbuffer</b>(3alleg4), <b>set_zbuffer</b>(3alleg4), <b>clear_zbuffer</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
