---
title: "s3d_pep_line_normals(3)"
name: "s3d_pep_line_normals"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_line_normals/"
description: "s3d_pep_line_normals – add normals to lines"
---

<p>s3d_pep_line_normals – add normals to lines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_line_normals(int object, const float *nbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Adds normal information to lines, giving each vertex of a line a normal information. This makes lines somewhat nicer, you'll need that especially when you're going to build wireframe models.</p>
<p>nbuf should contain n * 6 float values, for each vertex a normal vector (x,y,z), and you have 2 vertices for each line so that makes 6 float values per line in total.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
