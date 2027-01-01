---
title: "r3.in.v5d(1)"
name: "r3-in-v5d"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-in-v5d/"
description: "r3.in.v5d – Import 3-dimensional Vis5D files."
---

<p><i></i><b>r3.in.v5d</b> - Import 3-dimensional Vis5D files.</p> <h2>KEYWORDS</h2>
<p>raster3d, import, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.in.v5d r3.in.v5d --help r3.in.v5d input=name output=name [null_value=string] [type=string] [precision=string] [compression=string] [tiledimension=XxYxZ] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of V5D raster file to be imported</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output 3D raster map</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value <br/> Default: <i>none</i></dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Data type used in the output raster3d map <br/> Options: <i>default, double, float</i> <br/> Default: <i>default</i></dd> 
<dt><b>precision</b>=<i>string</i></dt> 
<dd>Number of digits used as mantissa in the internal map storage, 0 -23 for float, 0 - 52 for double, max or default <br/> Default: <i>default</i></dd> 
<dt><b>compression</b>=<i>string</i></dt> 
<dd>The compression method used in the output raster3d map <br/> Options: <i>default, zip, none</i> <br/> Default: <i>default</i></dd> 
<dt><b>tiledimension</b>=<i>XxYxZ</i></dt> 
<dd>The dimensions of the tiles used in the output raster3d map (XxYxZ or default: 16x16x8) <br/> Default: <i>default</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.in.v5d</i> imports 3-dimensional files (i.e. the V5D file with one variable and one time step). Otherwise, only first variable and timestep from 4/5D V5D file will be imported.</p>
<p>Vis5D is a system for interactive visualization of large 5D gridded data sets such as those produced by numerical weather models. The user can make isosurfaces, contour line slices, colored slices, volume renderings, etc. of data in a 3D raster map, then rotate and animate the images in real time. There’s also a feature for wind trajectory tracing, a way to make text annotations for publications, support for interactive data analysis, etc.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.out.v5d</i> <i></i></p> <h2>AUTHOR</h2>
<p>Jaro Hofierka, GeoModel s.r.o., Slovakia</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.in.v5d source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
