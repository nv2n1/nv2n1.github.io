---
title: "v.in.region(1)"
name: "v-in-region"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-region/"
description: "v.in.region – Creates a vector polygon from the current region extent."
---

<p><i></i><b>v.in.region</b> - Creates a vector polygon from the current region extent.</p> <h2>KEYWORDS</h2>
<p>vector, geometry</p> <h2>SYNOPSIS</h2>
<p>v.in.region v.in.region --help v.in.region [-d] output=name [type=string] [cat=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Densify lines using region resolution</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Select type: line or area <br/> Options: <i>line, area</i> <br/> Default: <i>area</i></dd> 
<dt><b>cat</b>=<i>integer</i></dt> 
<dd>Category value <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.region</i> creates a new vector map from current region extent.</p>
<p>If the output of <i>v.in.region</i> is to be used for raster reprojection, the <b>-d</b> flag should be used after setting the region to the raster map to be reprojected with <i>r.proj</i>.</p> <h2>EXAMPLE</h2>
<p>The example is based on the North Carolina sample data. To create a bounding box vector map based on a raster map, the computational region is first set to the raster map. Then a vector bounding box is created based on the actual computational region (in this case precisely reflecting the pixel geometry of the raster map), resulting in a new vector polygon: <br/>
</p>
<pre>g.region raster=soils_Kfactor -p
v.in.region output=soils_Kfactor_bbox
v.info map=soils_Kfactor_bbox
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.proj,</i> <i>v.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.region source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
