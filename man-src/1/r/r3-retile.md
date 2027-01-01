---
title: "r3.retile(1)"
name: "r3-retile"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-retile/"
description: "r3.retile – Retiles an existing 3D raster map with user defined x, y and z tile size."
---

<p><i></i><b>r3.retile</b> - Retiles an existing 3D raster map with user defined x, y and z tile size.</p> <h2>KEYWORDS</h2>
<p>raster3d, tiling, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.retile r3.retile --help r3.retile [-c] input=name output=name [tiledimension=XxYxZ] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Disable tile caching</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the retiled 3D raster map</dd> 
<dt><b>tiledimension</b>=<i>XxYxZ</i></dt> 
<dd>The dimensions of the tiles used in the output raster3d map (XxYxZ or default: 16x16x8) <br/> Default: <i>default</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.retile</i> writes a copy of an existing 3D raster map with a user defined number of tiles in x, y and z direction. The precision and the type of the original 3D raster map are used for the new retiled 3D raster map.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.cross.rast,</i> <i>r3.out.ascii,</i> <i>g.region,</i> <i>r.tile</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.retile source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
