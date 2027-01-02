---
title: "cgalsurf(7)"
name: "cgalsurf"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cgalsurf/"
description: "cgalsurf – 3D surface mesh extraction from volumetric image"
---

<p>cgalsurf – 3D surface mesh extraction from volumetric image</p> <h2>SYNOPSIS</h2>
<pre><code>cgalsurf input.inr threshold x0 y0 z0 r2 angle surf-size approx maxnode output.off &lt;randomseed&gt; &lt;init-size&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The cgalsurf utility extracts a surface mesh at a specified threshold (level-set) from a volumetric image - either in binary or gray-scale values, using the CGAL library (http://cgal.org). This utility is adapted based on the 3D surface generation demo in the CGAL package.</p>
<p>Please see https://doc.cgal.org/latest/Surface_mesher/ for details regarding the underlying algorithm.</p> <h2>OPTIONS</h2>
<p>This program accepts the following input parameters (all but the last two parameters are required):</p>
<dl> 
<dt><b>input.inr</b></dt> 
<dd>The input volumetric image in the INR format</dd> 
<dt><b>threshold</b></dt> 
<dd>A number representing the threshold at which the surface is extracted.</dd> 
<dt><b>x0</b></dt> 
<dd>The bounding sphere center x-coordinate</dd> 
<dt><b>y0</b></dt> 
<dd>The bounding sphere center y-coordinate</dd> 
<dt><b>z0</b></dt> 
<dd>The bounding sphere center y-coordinate</dd> 
<dt><b>r2</b></dt> 
<dd>The bounding sphere's radius squared</dd> 
<dt><b>angle</b></dt> 
<dd>Lower-bound of the angles (in degree) in surface triangles</dd> 
<dt><b>surf-size</b></dt> 
<dd>Lower-bound of the edge-length (in voxel unit) in surface triangles</dd> 
<dt><b>approx</b></dt> 
<dd>Upper-bound of the deviation distance (in voxel unit) of the surface triangles to the voxelated boundaries</dd> 
<dt><b>maxnode</b></dt> 
<dd>Upper-bound of the node numbers in the output mesh</dd> 
<dt><b>output.off</b></dt> 
<dd>Output surface mesh in the OFF format</dd> 
<dt><b>randomseed</b>|(optional, default: -1)</dt> 
<dd>Random number generator seed (large positive integer, -1 to use system clock)</dd> 
<dt><b>init-size</b>|(optional)</dt> 
<dd>The number of nodes in the initial surface (sampled on the bounding sphere) cgalmesh(7), cgalsimp2(7), cgalpoly(7), cork(7), meshfix(7), jmeshlib(7)</dd>
</dl> <h2>AUTHOR</h2>
<p>Laurent Rineau, Mariette Yvinec, and Qianqian Fang (fangqq@gmail.com)</p>
