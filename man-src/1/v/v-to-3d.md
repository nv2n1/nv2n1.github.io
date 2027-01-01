---
title: "v.to.3d(1)"
name: "v-to-3d"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-to-3d/"
description: "v.to.3d – Performs transformation of 2D vector features to 3D."
---

<p><i></i><b>v.to.3d</b> - Performs transformation of 2D vector features to 3D.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, 3D</p> <h2>SYNOPSIS</h2>
<p>v.to.3d v.to.3d --help v.to.3d [-rt] input=name [layer=string] [type=string[,string,...]] output=name [column=name] [height=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Reverse transformation; 3D vector features to 2D</dd> 
<dt><b>-t</b></dt> 
<dd>Do not copy attribute table</dd> 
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
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid</i> <br/> Default: <i>point,line,boundary,centroid</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of attribute column used for height <br/> Can be used for reverse transformation, to store height of points</dd> 
<dt><b>height</b>=<i>float</i></dt> 
<dd>Fixed height for 3D vector features</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>v.to.3d</i> module is used to transform 2D vector features to 3D. Height (z-coordinate) of 3D vector features can be specified by <b>height</b> parameter as fixed value or by <b>column</b> parameter.</p>
<p>The flag <b>-r</b> enables to perform reverse transformation, i.e., transform 3D vector to 2D by omitting z-coordinate. The height of input 3D features can be optionally stored in <b>column</b>.</p> <h2>NOTES</h2>
<p>When transforming 2D vector features to 3D based on attribute, all NULL values are silently converted to height 0.0.</p>
<p>The reverse transformation, 2D to 3D, is possible for points and lines. In the case of lines, the reverse transformation should be used only when all vertices of a line have the same z-coordinate (for example contours).</p> <h2>EXAMPLES</h2> <h3>Transform 2D vector features to 3D</h3>
<pre># convert z-values from string to double
v.db.addcolumn map=geodetic_pts columns=&quot;Z_VALUE_D double precision&quot;
v.db.update map=geodetic_pts column=Z_VALUE_D qcolumn=Z_VALUE
v.db.select map=geodetic_pts columns=cat,Z_VALUE,Z_VALUE_D
# convert 2D vector point map to 3D based on attribute
v.to.3d input=geodetic_pts out=geodetic_pts_3d column=Z_VALUE_D
</pre> <h3>Transform 3D vector features to 2D</h3>
<pre>v.to.3d -rt input=elev_lid792_bepts output=elev_lid_2d
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.transform,</i> <i>v.extrude,</i> <i>v.drape</i> <i></i></p> <h2>AUTHOR</h2>
<p>Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.to.3d source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
