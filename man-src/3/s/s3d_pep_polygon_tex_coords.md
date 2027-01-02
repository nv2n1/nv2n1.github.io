---
title: "s3d_pep_polygon_tex_coords(3)"
name: "s3d_pep_polygon_tex_coords"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_polygon_tex_coords/"
description: "s3d_pep_polygon_tex_coords – add texture coordinates to polygons"
---

<p>s3d_pep_polygon_tex_coords – add texture coordinates to polygons</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_polygon_tex_coords(int object, const float *tbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Pimp the latest n polygons with texture coordinates. tbuf has 6*n float values for its entries, which are supplied in the order as in s3d_pep_polygon_tex_coord()</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
