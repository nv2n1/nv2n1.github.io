---
title: "s3d_load_polygon_normals(3)"
name: "s3d_load_polygon_normals"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_load_polygon_normals/"
description: "s3d_load_polygon_normals – add normals to polygon"
---

<p>s3d_load_polygon_normals – add normals to polygon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_load_polygon_normals(int object, const float *nbuf, uint32_t start, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Just as s3d_pep_polygon_normals(), with the difference you won't alter the latest n polygons but n polygons starting with index start.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
