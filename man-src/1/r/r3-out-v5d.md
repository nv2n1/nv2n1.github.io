---
title: "r3.out.v5d(1)"
name: "r3-out-v5d"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-out-v5d/"
description: "r3.out.v5d – Exports GRASS 3D raster map to 3-dimensional Vis5D file."
---

<p><i></i><b>r3.out.v5d</b> - Exports GRASS 3D raster map to 3-dimensional Vis5D file.</p> <h2>KEYWORDS</h2>
<p>raster3d, export, output, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.out.v5d r3.out.v5d --help r3.out.v5d [-m] input=string output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Use map coordinates instead of xyz coordinates</dd> 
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
<dt><b>input</b>=<i>string</i> <b>[required]</b></dt> 
<dd>3D raster map to be converted to Vis5D (V5D) file</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for V5D output file</dd>
</dl><h2>DESCRIPTION</h2>
<p>Exports 3D raster maps to V5D format. The <i>map</i> parameter is a valid 3D raster map in the current mapset search path. The <i>output</i> parameter is the name of a V5D file which will be written in the current working directory.</p>
<p>Vis5D is a system for interactive visualization of large 5D gridded data sets such as those produced by numerical weather models. The user can make isosurfaces, contour line slices, colored slices, volume renderings, etc. of data in a 3D raster map, then rotate and animate the images in real time. There’s also a feature for wind trajectory tracing, a way to make text annotations for publications, support for interactive data analysis, etc.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.in.v5d,</i> <i>r3.out.vtk</i> <i></i></p> <h2>AUTHOR</h2>
<p>Jaro Hofierka, GeoModel s.r.o., Slovakia</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.out.v5d source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
