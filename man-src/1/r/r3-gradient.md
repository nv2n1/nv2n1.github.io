---
title: "r3.gradient(1)"
name: "r3-gradient"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-gradient/"
description: "r3.gradient – Computes gradient of a 3D raster map and outputs gradient components as three 3D raster maps."
---

<p><i></i><b>r3.gradient</b> - Computes gradient of a 3D raster map and outputs gradient components as three 3D raster maps.</p> <h2>KEYWORDS</h2>
<p>raster3d, gradient, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.gradient r3.gradient --help r3.gradient input=name output=grad_x,grad_y,grad_z[,grad_x,grad_y,grad_z,...] [blocksize=size_x,size_y,size_z[,size_x,size_y,size_z,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input 3D raster map</dd> 
<dt><b>output</b>=<i>grad_x,grad_y,grad_z[,</i><i>grad_x,grad_y,grad_z</i>,...] <b>[required]</b></dt> 
<dd>Name for output 3D raster map(s)</dd> 
<dt><b>blocksize</b>=<i>size_x,size_y,size_z[,</i><i>size_x,size_y,size_z</i>,...]</dt> 
<dd>Size of blocks <br/> Default: <i>30,30,20</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>Module <i>r3.gradient</i> computes gradient from a 3D raster map. Results are three 3D raster maps describing the x, y, z components of the computed gradient field.</p> <h2>EXAMPLES</h2>
<pre># create a 3D raster
g.region s=0 n=100 w=0 e=100 b=0 t=100 -p
r3.mapcalc &quot;test_gradient = sqrt(row()*row() +col()*col()+ depth()*depth())&quot;
# compute gradient
r3.gradient input=test_gradient output=grad_x,grad_y,grad_z
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.flow,</i> <i>r.flow</i> <i></i></p> <h2>AUTHOR</h2>
<p>Anna Petrasova, NCSU GeoForAll Lab, developed during GSoC 2014.</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.gradient source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
