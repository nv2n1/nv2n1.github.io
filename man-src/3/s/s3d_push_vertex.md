---
title: "s3d_push_vertex(3)"
name: "s3d_push_vertex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_push_vertex/"
description: "s3d_push_vertex – push vertex"
---

<p>s3d_push_vertex – push vertex</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_push_vertex(int object, float x, float y, float z);</code></pre><h2>DESCRIPTION</h2>
<p>Pushes a vertex onto the vertex stack. Make sure that you count how many vertices you've pushed because you'll need that for referencing when you push your polygons.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
