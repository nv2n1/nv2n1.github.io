---
title: "t.rast3d.extract(1)"
name: "t-rast3d-extract"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast3d-extract/"
description: "t.rast3d.extract – Extracts a subset of a space time 3D raster dataset."
---

<p><i></i><b>t.rast3d.extract</b> - Extracts a subset of a space time 3D raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, extract, raster3d, voxel, time</p> <h2>SYNOPSIS</h2>
<p>t.rast3d.extract t.rast3d.extract --help t.rast3d.extract [-n] input=name [where=sql_query] [expression=string] output=name [basename=string] [suffix=name] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Register Null maps</dd> 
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
<dd>Name of the input space time raster3d dataset</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>expression</b>=<i>string</i></dt> 
<dd>The r3.mapcalc expression assigned to all extracted 3D raster maps</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time raster3d dataset</dd> 
<dt><b>basename</b>=<i>string</i></dt> 
<dd>Basename of the new generated 3D raster maps</dd> 
<dt><b>suffix</b>=<i>name</i></dt> 
<dd>Suffix to add at basename: set ’gran’ for granularity, ’time’ for the full time format, ’num’ for numerical suffix with a specific number of digits (default %%05) <br/> Default: <i>gran</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r3.mapcalc processes to run in parallel <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast3d.extract</i> is used to extract a subset of a space time 3D raster dataset and to store that subset in a different space time 3D raster dataset. It has exactly the same functionality as t.rast.extract. The only difference is the that this module works on STR3DS and 3D raster maps.</p>
<p>Please refer to t.rast.extract for documentation and examples.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.extract,</i> <i>t.create,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast3d.extract source code (history)</p>
<p>Latest change: Tuesday Jan 27 12:40:13 2026 in commit: 5e8b13d47dd4fc81efa5abefe90c34f7a8291fb9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
