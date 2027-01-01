---
title: "v.drape(1)"
name: "v-drape"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-drape/"
description: "v.drape – Converts 2D vector features to 3D by sampling of elevation raster map."
---

<p><i></i><b>v.drape</b> - Converts 2D vector features to 3D by sampling of elevation raster map.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, sampling, 3D, surface information</p> <h2>SYNOPSIS</h2>
<p>v.drape v.drape --help v.drape input=name [layer=string] [cats=range] [where=sql_query] [type=string[,string,...]] output=name elevation=name [method=string] [scale=float] [null_value=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid</i> <br/> Default: <i>point,line,boundary,centroid</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>elevation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Elevation raster map for height extraction</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Sampling interpolation method <br/> Options: <i>nearest, bilinear, bicubic</i> <br/> Default: <i>nearest</i> <br/> <b>nearest</b>: Nearest-neighbor interpolation <br/> <b>bilinear</b>: Bilinear interpolation <br/> <b>bicubic</b>: Bicubic interpolation</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale factor sampled raster values <br/> Default: <i>1.0</i></dd> 
<dt><b>null_value</b>=<i>float</i></dt> 
<dd>Height for sampled raster NULL values</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.drape</i> converts 2D/3D vector data into 3D vector format via sampling of an elevation surface. Three sampling algorithms adapted from <i>v.sample</i> were incorporated into this module: nearest neighbor, bilinear, and cubic convultion.</p>
<p><i>v.drape</i> will skip vector features outside of current computational region or where raster map has NULL value. It’s possible to include all vector features by specifying height value that will be assigned to verticles whose values can not be determined from raster map.</p> <h2>NOTES</h2>
<p>Additional vertices can be added to the input 2D vector map with <i>v.split</i>.</p>
<p>The module can be used in conjunction with <i>v.out.pov</i> and <i>r.out.pov</i> to export a complete set of vector and raster data for display in POVRAY.</p> <h2>EXAMPLES</h2>
<p>Spearfish example: <br/>
</p>
<pre>v.drape in=roads elevation=elevation.10m method=bilinear out=roads3d
v.info roads3d
</pre>
<p>Create 3D vector roads map containing only &quot;unimproved&quot; roads. Set road height to 1000 m for all parts without height information. <br/>
</p>
<pre>v.drape input=roads type=line elevation=elevation.dem output=roads_3d \
        method=nearest scale=1.0 where=’cat=5’ layer=1 null_value=1000
</pre> <h3>POVRAY example</h3>
<pre>#export the vector data
v.drape in=roads out=roads3d elevation=elevation.10m
v.out.pov roads3d out=roads3d.pov
#export the raster data
r.out.pov elevation.10m tga=elevation.tga
r.out.png landcover.30m out=landcover30m.png
# now write a complete povray-script and launch povray
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.extrude,</i> <i>v.to.3d,</i> <i>r.out.pov,</i> <i>v.in.region,</i> <i>v.out.pov,</i> <i>v.overlay,</i> <i>v.split,</i> <i>v.what.rast</i> <i></i></p> <h2>AUTHORS</h2>
<p>Dylan Beaudette, University of California at Davis. <br/> Updated for GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.drape source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
