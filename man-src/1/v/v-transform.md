---
title: "v.transform(1)"
name: "v-transform"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-transform/"
description: "v.transform – Performs an affine transformation (shift, scale and rotate) on vector map."
---

<p><i></i><b>v.transform</b> - Performs an affine transformation (shift, scale and rotate) on vector map.</p> <h2>KEYWORDS</h2>
<p>vector, transformation, geometry, GCP</p> <h2>SYNOPSIS</h2>
<p>v.transform v.transform --help v.transform [-twxyab] input=name [layer=string] output=name [xshift=float] [yshift=float] [zshift=float] [xscale=float] [yscale=float] [zscale=float] [zrotation=float] [columns=name[,name,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Shift all z values to bottom=0</dd> 
<dt><b>-w</b></dt> 
<dd>Swap coordinates x, y and then apply other parameters</dd> 
<dt><b>-x</b></dt> 
<dd>Swap coordinates x, z and then apply other parameters</dd> 
<dt><b>-y</b></dt> 
<dd>Swap coordinates y, z and then apply other parameters</dd> 
<dt><b>-a</b></dt> 
<dd>Swap coordinates after the other transformations</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>xshift</b>=<i>float</i></dt> 
<dd>Shifting value for x coordinates <br/> Default: <i>0.0</i></dd> 
<dt><b>yshift</b>=<i>float</i></dt> 
<dd>Shifting value for y coordinates <br/> Default: <i>0.0</i></dd> 
<dt><b>zshift</b>=<i>float</i></dt> 
<dd>Shifting value for z coordinates <br/> Default: <i>0.0</i></dd> 
<dt><b>xscale</b>=<i>float</i></dt> 
<dd>Scaling factor for x coordinates <br/> Default: <i>1.0</i></dd> 
<dt><b>yscale</b>=<i>float</i></dt> 
<dd>Scaling factor for y coordinates <br/> Default: <i>1.0</i></dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Scaling factor for z coordinates <br/> Default: <i>1.0</i></dd> 
<dt><b>zrotation</b>=<i>float</i></dt> 
<dd>Rotation around z axis in degrees (counter-clockwise) <br/> Default: <i>0.0</i></dd> 
<dt><b>columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of attribute column(s) used as transformation parameters <br/> Format: parameter:column, e.g. xshift:xs,yshift:ys,zrot:zr</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.transform</i> performs an affine transformation (translate and rotate) of a vector map. An affine transform includes one or several linear transformations (scaling, rotation) and translation (shifting). Several linear transformations can be combined in a single operation. The command can be used to georeference unreferenced vector maps or to modify existing geocoded maps.</p> <h2>NOTES</h2>
<p>Coordinate transformation based on Ground Control Points (GCPs) is done by <i>v.rectify</i> and not supported by <i>v.transform</i>.</p>
<p>Transformation parameters (i.e. <i>xshift</i>, <i>yshift</i>, etc.) can be fetched from attribute table connected to the vector map. In this case vector objects can be transformed with different parameters based on their category number. If the parameter cannot be fetched from the table, default value is used instead.</p>
<p>Note that the transformation matrix can be printed by <i>m.transform</i>.</p> <h2>EXAMPLE</h2> <h3>DXF/DWG drawings</h3>
<p>Most DXF/DWG drawings are done within XY coordinate space. To transform them to a national grid, we can use <i>v.transform</i> together with <i>v.rectify</i> and a first-order transformation. <br/>
</p>
<pre>v.transform -t in=watertowerXY out=watertower_z zscale=0.04 zshift=1320
v.rectify in=watertower_z out=watertowerUTM points=wt.points order=1
</pre> <h3>Extrude 2D vector points to 3D based on attribute column values</h3>
<p>Spearfish example with manual table editing for vertical shift: <br/>
</p>
<pre># work on own map copy:
g.copy vect=archsites@PERMANENT,myarchsites
# add new ’zs’ column to later store height of each site:
v.db.addcolumn myarchsites col=&quot;zs double precision&quot;
v.db.update myarchsites layer=1 column=zs value=&quot;cat * 1000&quot;
# perform z transformation:
v.transform -t input=archsites output=myarchsites3d column=&quot;zshift:zs&quot; table=&quot;archsites_t&quot;
# drop table containing transformation parameters:
echo &quot;drop table archsites_t&quot; | db.execute
</pre>
<p>The resulting map is a 3D vector map.</p> <h3>Extrude 2D vector points to 3D based on attribute column values</h3>
<p>Spearfish example with automated elevation extraction for vertical shift: <br/>
</p>
<pre># work on own map copy:
g.copy vect=archsites@PERMANENT,myarchsites
# add new ’zs’ column to later store height of each site:
v.db.addcolumn myarchsites col=&quot;zs double precision&quot;
# set region to elevation map and fetch individual heights:
g.region raster=elevation.10m -p
v.what.rast myarchsites rast=elevation.10m col=zs
# verify:
v.db.select myarchsites
# perform transformation to 3D
v.transform -t myarchsites output=myarchsites3d column=&quot;zshift:zs&quot; layer=1
# drop table containing transformation parameters
v.db.dropcolumn myarchsites3d col=zs
</pre>
<p>The resulting map is a 3D vector map.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>m.transform,</i> <i>i.rectify,</i> <i>v.rectify,</i> <i>r.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-irst, Trento, Italy, <br/> Column support added by Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy (2007/09)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.transform source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
