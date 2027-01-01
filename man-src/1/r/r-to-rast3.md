---
title: "r.to.rast3(1)"
name: "r-to-rast3"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-to-rast3/"
description: "r.to.rast3 – Converts 2D raster map slices to one 3D raster volume map."
---

<p><i></i><b>r.to.rast3</b> - Converts 2D raster map slices to one 3D raster volume map.</p> <h2>KEYWORDS</h2>
<p>raster, conversion, voxel</p> <h2>SYNOPSIS</h2>
<p>r.to.rast3 r.to.rast3 --help r.to.rast3 [-m] input=name[,name,...] output=name [tilesize=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Use 3D raster mask (if exists) with output map</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>2D raster maps which represent the slices</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output 3D raster map</dd> 
<dt><b>tilesize</b>=<i>integer</i></dt> 
<dd>The maximum tile size in kilo bytes. Default is 32KB. <br/> Default: <i>32</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.to.rast3</i> converts 2D raster map(s) into one raster3D map. It is important to properly set the 3D region settings, especially number or layers and depth of layers. If the 2D and 3D region settings are different, the 2D resolution will be adjusted to the 3D resolution. <br/>
</p>
<table> <tr> <td><i>How r.to.rast3 works</i></td> </tr>
</table> <h2>NOTES</h2>
<p>Every 2D raster map is copied as one slice to the raster3D map. Slices are counted from bottom to the top, so the bottom slice has to be number 1. <br/> If less number of 2D raster maps are provided than defined depths, the last given 2D map is used to fill up the remaining raster3D slices to the top.</p> <h2>EXAMPLES</h2> <h3>EXAMPLE 1</h3>
<p>This example shows how to convert 6 maps into one 3D map with 6 layers. <br/>
</p>
<pre># Mapset data in dataset slovakia3d
g.region raster=prec_1,prec_2,prec_3,prec_4,prec_5,prec_6 -p
g.region b=0 t=600 tbres=100 res3=100 -p3
r.to.rast3 input=prec_1,prec_2,prec_3,prec_4,prec_5,prec_6 output=new_3dmap
</pre> <h3>EXAMPLE 2</h3>
<p>This example shows how to convert 3 maps into one 3D map with 6 layers. <br/>
</p>
<pre># Mapset data in dataset slovakia3d
g.region b=0 t=600 tbres=100 res3=100 -p3
r.to.rast3 input=prec_1,prec_2,prec_3 output=new_3dmap
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r3.to.rast,</i> <i>r.to.rast3elev</i> <i></i></p> <h2>AUTHOR</h2>
<p>Soeren Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r.to.rast3 source code (history)</p>
<p>Latest change: Tuesday Feb 18 17:20:26 2025 in commit: 688e625e7db3be9a465ce99ba25f36d2ebdd5aeb</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
