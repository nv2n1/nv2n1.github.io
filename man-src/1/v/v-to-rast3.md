---
title: "v.to.rast3(1)"
name: "v-to-rast3"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-to-rast3/"
description: "v.to.rast3 – Converts a vector map (only points) into a 3D raster map."
---

<p><i></i><b>v.to.rast3</b> - Converts a vector map (only points) into a 3D raster map.</p> <h2>KEYWORDS</h2>
<p>vector, conversion, voxel</p> <h2>SYNOPSIS</h2>
<p>v.to.rast3 v.to.rast3 --help v.to.rast3 input=name [layer=string] output=name column=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output 3D raster map</dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column (data type must be numeric)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.to.rast3</i> converts a GRASS 3D vector point map to a GRASS 3D raster map.</p> <h2>NOTES</h2>
<p>When converting from a 3D vector point layer to a 3D raster map a vector point is converted into a single 3D raster cell (voxel) representing the location of the vector point. As 3D raster cell value the database attribute of the vector point is stored with floating point precision. <br/>
</p>
<table> <tr> <td><i>Fig: This screenshot shows the result of the v.to.rast3 test. Visualized are the cube of the GRASS region, the vector points as black dots and the voxel cells as wireframe model. Only cells with non-null values are shown.</i></td> </tr>
</table> <h2>SEE ALSO</h2>
<p><i>g.region</i></p> <h2>AUTHORS</h2>
<p>Original s.to.rast3: Jaro Hofierka, Geomodel s.r.o. <br/> Updated by Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: v.to.rast3 source code (history)</p>
<p>Latest change: Tuesday Feb 25 14:08:58 2025 in commit: 429a8843c38637325f11575789155d5888d03270</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
