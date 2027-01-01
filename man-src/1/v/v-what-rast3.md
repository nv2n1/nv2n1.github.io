---
title: "v.what.rast3(1)"
name: "v-what-rast3"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-what-rast3/"
description: "v.what.rast3 – Uploads 3D raster values at positions of vector points to the table."
---

<p><i></i><b>v.what.rast3</b> - Uploads 3D raster values at positions of vector points to the table.</p> <h2>KEYWORDS</h2>
<p>vector, sampling, raster, position, querying, attribute table, surface information</p> <h2>SYNOPSIS</h2>
<p>v.what.rast3 v.what.rast3 --help v.what.rast3 map=name [layer=string] raster_3d=name column=name [where=sql_query] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector points map for which to edit attributes <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>raster_3d</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of existing 3D raster map to be queried</dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column to be updated with the query result</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.what.rast3</i> reads 3D raster value for each point in the vector and updates <b>col</b> column in vector attribute table by this value. The column should be type double. This module is based on v.what.rast. <br/> If more points have the same category, attribute value is set to NULL. If 3D raster values is NULL, attribute value is set to NULL.</p>  <h2>EXAMPLES</h2>
<p>A) Reading values from 3D raster map at position of vector points, writing these values into a column of the attribute table connected to the vector map: <br/>
</p>
<pre>v.what.rast3 map=pnts raster3d=plume column=concentration
</pre>
<p>B) In case of a vector map without attached attribute table, first add a new attribute table. This table is then populated with values queried from the raster map: <br/>
</p>
<pre># create new random 3d vector points map
v.random -z output=pnts npoints=100 zmin=0  zmax=50
# add new table, link to map
v.db.addtable map=pnts column=&quot;concentration double precision&quot;
# query raster map and upload values to vector table into specified column
g.region raster3d=plume -p
v.what.rast3 map=pnts raster3d=plume column=concentration
# verify new attribute table:
v.db.select map=pnts
# verify statistics of uploaded values:
v.univar map=pnts column=concentration type=point
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.db.addtable,</i> <i>v.db.select,</i> <i>v.what.rast,</i> <i>v.what.vect,</i> <i>v.univar</i> <i></i></p> <h2>AUTHOR</h2>
<p>Soeren Gebbert, heavily based on v.what.rast by Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: v.what.rast3 source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
