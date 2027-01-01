---
title: "v.extrude(1)"
name: "v-extrude"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-extrude/"
description: "v.extrude – Extrudes flat vector features to 3D vector features with defined height. Optionally the height can be derived from sampling of elevation raster map."
---

<p><i></i><b>v.extrude</b> - Extrudes flat vector features to 3D vector features with defined height. <br/> Optionally the height can be derived from sampling of elevation raster map.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, sampling, 3D</p> <h2>SYNOPSIS</h2>
<p>v.extrude v.extrude --help v.extrude [-t] input=name [layer=string] [cats=range] [where=sql_query] [type=string[,string,...]] output=name [zshift=float] [height=float] [height_column=name] [elevation=name] [method=string] [scale=float] [null_value=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Trace elevation</dd> 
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
<dd>Input feature type <br/> Options: <i>point, line, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>zshift</b>=<i>float</i></dt> 
<dd>Shifting value for z coordinates <br/> Default: <i>0</i></dd> 
<dt><b>height</b>=<i>float</i></dt> 
<dd>Fixed height for 3D vector features</dd> 
<dt><b>height_column</b>=<i>name</i></dt> 
<dd>Name of attribute column with feature height</dd> 
<dt><b>elevation</b>=<i>name</i></dt> 
<dd>Elevation raster map for height extraction</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Sampling interpolation method <br/> Options: <i>nearest, bilinear, bicubic</i> <br/> Default: <i>nearest</i> <br/> <b>nearest</b>: Nearest-neighbor interpolation <br/> <b>bilinear</b>: Bilinear interpolation <br/> <b>bicubic</b>: Bicubic interpolation</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale factor sampled raster values <br/> Default: <i>1.0</i></dd> 
<dt><b>null_value</b>=<i>float</i></dt> 
<dd>Height for sampled raster NULL values</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.extrude</i> creates faces, kernels or 3D lines based on input 2D vector features. Points are converted to 3D vertical lines, lines to faces and areas to volumes (composition of closed set of faces and kernel).</p>
<p>If <b>elevation</b> parameter is used then 3D vector features follow the elevation model by using individual elevation values for the vertices. Height for vertices is interpolated from elevation raster map using given interpolation <b>method</b>.</p> <h2>NOTES</h2>
<p><i>v.extrude</i> extrudes vector features which means that points are converted to vertical lines. Lines and area boundaries are extruded to a set of faces, each segment defines one face. Area centroids are written as kernels. Area as a composition of boundaries and centroid is stored as a closed set of faces and kernel which define a volume.</p>
<p>For conversion of 2D points or lines to 3D can be used <i>v.to.3d</i> or <i>v.drape</i>. In opposite to <i>v.extrude</i>, these modules do not extrude vector features, they defines z-coordinate for the features from given parameters or by sampling elevation raster map values. It means that no feature type conversion is applied, points remain still points in the output vector map. Same applies for the lines.</p>
<p><i>v.extrude</i> modifies only features geometry. Feature categories remain untouched and attribute data is copied from input vector map to the output.</p>
<p>By default, all features (including features without category) from input vector map are processed (<b>layer=-1</b>). Feature selection can be applied by <b>layer</b>, <b>cats</b> or <b>where</b> parameter.</p> <h2>EXAMPLES</h2> <h3>3D houses with fixed height</h3>
<pre>v.extrude input=houses output=houses3D height=5 type=area
</pre> <h3>3D houses with individual height</h3>
<pre>v.extrude input=houses output=houses3D elevation=dem height_column=height type=area
</pre> <h3>Convert 2D points to 3D vertical lines with fixed height</h3>
<pre>v.extrude input=geodetic_pts output=points3D height=200 type=point
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.transform,</i> <i>v.drape,</i> <i>v.to.3d</i> <i></i></p>
<p><i></i> <i>wxGUI 3D viewer</i> <i></i></p> <h2>AUTHORS</h2>
<p>Jachym Cepicky, <br/> Updated for GRASS 7 by Martin Landa, FBK-irst, Italy and Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.extrude source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
