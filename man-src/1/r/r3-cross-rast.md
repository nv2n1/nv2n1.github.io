---
title: "r3.cross.rast(1)"
name: "r3-cross-rast"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-cross-rast/"
description: "r3.cross.rast – Creates cross section 2D raster map from 3D raster map based on 2D elevation map"
---

<p><i></i><b>r3.cross.rast</b> - Creates cross section 2D raster map from 3D raster map based on 2D elevation map</p> <h2>KEYWORDS</h2>
<p>raster3d, profile, raster, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.cross.rast r3.cross.rast --help r3.cross.rast [-m] input=string elevation=string output=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Use 3D raster mask (if exists) with input map</dd> 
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
<dd>Input 3D raster map for cross section</dd> 
<dt><b>elevation</b>=<i>string</i> <b>[required]</b></dt> 
<dd>2D elevation map used to create the cross section map</dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Resulting cross section 2D raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.cross.rast</i> creates a cross section 2D map from one 3D raster volume map based on a 2D elevation map. It checks if the value of the elevation map is located in the z-coordinate space of the 3D map. If so, the 3D voxel value for this position is transferred to the related cross section output map cell, otherwise the NULL value is set. <br/>
</p>
<table> <tr> <td><i>How r3.cross.rast works</i></td> </tr>
</table>
<p>If the 2D and 3D region settings are different, the 2D resolution will be adjust to the 3D resolution.</p> <h2>NOTES</h2>
<p>To create a cut plane elevation map use <i>r.mapcalc</i>. Some examples:</p> <ul> <li>To create a cut plane elevation map in x direction type <br/> <i>r.mapcalc &quot;cutplane = col()*x&quot;</i>, <br/> x be the value for the elevation. If the range of col() is 1 ... 10, the elevation map has the range 1 ... 10 if x == 1 and if x == 10 the range 10 ... 100</li> <li>To create a cut plane elevation map in y direction type <br/> <i>r.mapcalc &quot;cutplane = row()*x&quot;</i>, <br/> x be the value for the elevation. If the range of col() is 1 ... 10, the elevation map has the range 1 ... 10 if x == 1 and if x == 10 the range 10 ... 100</li> <li>The user can also make a cut in y and x direction with <i>r.mapcalc</i> by using <br/> <i>r.mapcalc &quot;cutplane = (row()+col())*x&quot;</i></li>
</ul> <h2>EXAMPLES</h2> <h3>Simple Spearfish example</h3>
<pre>g.region -d
g.region res=150 res3=150 t=1000 b=0 tbres=100
# synthetic data, could be geological structures:
r3.mapcalc &quot;map3d = sin(row())+sin(col())+sin(depth()*depth())&quot;
#create a cutplane map
r.mapcalc &quot;cutplane = col()*10&quot;
#create the cross section map
r3.cross.rast input=map3d elevation=cutplane output=crosssection
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.mapcalc,</i> <i>r3.mapcalc,</i> <i>r3.to.rast</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.cross.rast source code (history)</p>
<p>Latest change: Saturday Jul 26 17:35:15 2025 in commit: ab6f35014ec46c07f76b93fa6268ef9e4fa4b3b2</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
