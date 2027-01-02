---
title: "cgalpoly(7)"
name: "cgalpoly"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cgalpoly/"
description: "cgalpoly – 3D mesh generation from polyhedral surfaces"
---

<p>cgalpoly – 3D mesh generation from polyhedral surfaces</p> <h2>SYNOPSIS</h2>
<pre><code>cgalpoly input.off output.mesh &lt;angle|30&gt; &lt;surf-size|6&gt; &lt;approx|4&gt; &lt;rad-edge-ratio|3&gt; &lt;tetra-size|8&gt; &lt;randomseed|-1&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The cgalpoly utility is a surface-mesh-to-tetrahedral-mesh converter based on the CGAL library (http://cgal.org). This utility is capable of reading a surface model made of triangular patches and generating a tetrahedral mesh conforming to the surface.</p>
<p>Please see https://doc.cgal.org/latest/Mesh_3/ for details regarding the underlying algorithm.</p> <h2>OPTIONS</h2>
<p>This program accepts the following input parameters:</p>
<dl> 
<dt><b>input.off</b>|(required)</dt> 
<dd>The input data file in the OFF format</dd> 
<dt><b>output.mesh</b>|(required)</dt> 
<dd>The output mesh file in the MEDIT format</dd> 
<dt><b>angle</b>|(optional, default: 30)</dt> 
<dd>Lower-bound of the angles (in degree) in surface triangles</dd> 
<dt><b>surf-size</b>|(optional, default: 6)</dt> 
<dd>Lower-bound of the edge-length (in voxel unit) in surface triangles</dd> 
<dt><b>approx</b>|(optional, default: 4)</dt> 
<dd>Upper-bound of the deviation distance (in voxel unit) of the surface triangles to the voxelated boundaries</dd> 
<dt><b>rad-edge-ratio</b>|(optional, default: 3)</dt> 
<dd>Upper-bound of the radius-to-edge ratio of the surface triangles</dd> 
<dt><b>tetra-size</b>|(optional, default: 8)</dt> 
<dd>Lower-bound of the tetrahedron volume (in voxel^3) of the 3D mesh</dd> 
<dt><b>randomseed</b>|(optional, default: -1)</dt> 
<dd>Random number generator seed (large positive integer, -1 to use system clock)</dd>
</dl> <h2>SEE ALSO</h2>
<p>cgalmesh(7), cgalsurf(7), cgalsimp2(7), cork(7), meshfix(7), jmeshlib(7)</p> <h2>AUTHOR</h2>
<p>Qianqian Fang (fangqq@gmail.com)</p>
