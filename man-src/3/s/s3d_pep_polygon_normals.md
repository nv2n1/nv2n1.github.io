---
title: "s3d_pep_polygon_normals(3)"
name: "s3d_pep_polygon_normals"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_polygon_normals/"
description: "s3d_pep_polygon_normals – add normals to polygon"
---

<p>s3d_pep_polygon_normals – add normals to polygon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_polygon_normals(int object, const float *nbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Adds normal information to polygons, giving each vertex of a polygon a normal information. With this, you can achieve smoothed edge effects.</p>
<p>nbuf should contain n * 9 float values, for each vertex a normal vector (x,y,z), and you have 3 vertices for each Polygon so that makes 9 float values per Polygon in total. Don't worry if you don't use this, it's kind of hard to calculate and the server will always use some proper normal values (same for every vertex, calculated by the plane which is defined by the 3 points of the polygon.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
