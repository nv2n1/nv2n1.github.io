---
title: "s3d_push_vertices(3)"
name: "s3d_push_vertices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_push_vertices/"
description: "s3d_push_vertices – push many vertices"
---

<p>s3d_push_vertices – push many vertices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_push_vertices(int object, const float *vbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Push some vertices from an array. that's much better for performing than using s3d_push_vertex() if you have a lot of vertices (and that's probably the usual case).</p>
 <pre> float vertices[] = { 0.0, 0.0, 0.0,
                      1.0, 2.0, 3.0,
                      3.0, 2.0, 1.0};
 s3d_push_vertices(object, vertices, 3); // pushing 3 vertices</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
