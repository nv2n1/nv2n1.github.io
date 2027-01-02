---
title: "s3d_pep_polygon_tex_coord(3)"
name: "s3d_pep_polygon_tex_coord"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_polygon_tex_coord/"
description: "s3d_pep_polygon_tex_coord – add texture coordinates to polygon"
---

<p>s3d_pep_polygon_tex_coord – add texture coordinates to polygon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_polygon_tex_coord(int object, float x1, float y1, float x2, float y2, float x3, float y3);</code></pre><h2>DESCRIPTION</h2>
<p>Pimp the last polygon pushed with some textures coordinates, x and y values for each vertex point respectively. Those values may be between 0 and 1 and are vertex points on the texture defined in the material of the polygon. If you have more polygons which should get a texture, use s3d_pep_polygon_tex_coords()</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
