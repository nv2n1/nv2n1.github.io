---
title: "v.what.rast(1)"
name: "v-what-rast"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-what-rast/"
description: "v.what.rast – Uploads raster values at positions of vector points to the table."
---

<p><i></i><b>v.what.rast</b> - Uploads raster values at positions of vector points to the table.</p> <h2>KEYWORDS</h2>
<p>vector, sampling, raster, position, querying, attribute table, surface information</p> <h2>SYNOPSIS</h2>
<p>v.what.rast v.what.rast --help v.what.rast [-ip] map=name [layer=string] [type=string[,string,...]] raster=name [column=name] [where=sql_query] [separator=character] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Interpolate values from the nearest four cells</dd> 
<dt><b>-p</b></dt> 
<dd>Print categories and values instead of updating the database</dd> 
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
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, centroid</i> <br/> Default: <i>point</i></dd> 
<dt><b>raster</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of existing raster map to be queried</dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of attribute column to be updated with the query result</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator for CSV style output <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>comma</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.what.rast</i> retrieves raster value from a given raster map for each point or centroid stored in a given vector map. It can update a <b>column</b> in the linked vector attribute table with the retrieved raster cell value or print it.</p>
<p>The column type needs to be numeric (integer, float, double, ...). If the column doesn’t exist in the vector attribute table than the module will create the new column of type corresponding with the input raster map.</p>
<p>If the <b>-p</b> flag is used, then the attribute table is not updated and the results are printed to standard output.</p>
<p>If the <b>-i</b> flag is used, then the value to be uploaded to the database is interpolated from the four nearest raster cells values using an inverse distance weighting method (IDW). This is useful for cases when the vector point density is much higher than the raster cell size.</p> <h2>NOTES</h2>
<p>Points and centroid with shared category number cannot be processed. To solved this, unique categories may be added with <i>v.category</i> in a separate layer.</p>
<p>If multiple points have the same category, the attribute value is set to NULL. If the raster value is NULL, then attribute value is set to NULL.</p>
<p><i>v.what.rast</i> operates on the attribute table. To modify the vector geometry instead, use <i>v.drape</i>.</p>
<p>Categories and values are output unsorted with the print flag. To sort them pipe the output of this module into the UNIX sort tool (sort -n). If you need coordinates, after sorting use <i>v.out.ascii</i> and the UNIX paste tool (paste -d’|’). In the case of a NULL result, a &quot;*&quot; will be printed in lieu of the value.</p>
<p>The interpolation flag is only useful for continuous value raster maps, if a categorical raster is given as input the results will be nonsense. Since the search window is limited to four raster cells there may still be raster cell-edge artifacts visible in the results, this compromise has been made for processing speed. If one or more of the nearest four raster cells is NULL, then only the raster cells containing values will be used in the weighted average.</p> <h2>EXAMPLES</h2> <h3>Transferring raster values into existing attribute table of vector points map</h3>
<p>Reading values from raster map at position of vector points, writing these values into a column of the attribute table connected to the vector map:</p>

<pre># work on copy of original geodetic points map
g.copy vector=geodetic_pts,mygeodetic_pts
# set computational region to raster map to be queried
g.region raster=elev_state_500m -p
# query raster cells (a new column will be added to existing table)
v.what.rast map=mygeodetic_pts raster=elev_state_500m column=height
# compare official geodetic heights to those of elevation model
v.db.select map=mygeodetic_pts columns=Z_VALUE,height separator=comma
</pre> <h3>Transferring raster values into new vector points map</h3>
<p>In case of a vector map without attached attribute table, first add a new attribute table. This table is then populated with values queried from the raster map:</p>

<pre># create new random vector points map
v.random pnts n=100
# add new table, link to map
v.db.addtable map=pnts column=&quot;height double precision&quot;
# set computational region to raster map to be queried
g.region raster=elevation -p
# query raster map and upload values to vector table into specified column
v.what.rast map=pnts raster=elevation column=height
# verify new attribute table:
v.db.select pnts
# verify statistics of uploaded values:
v.univar map=pnts column=height type=point
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.category,</i> <i>v.db.addtable,</i> <i>v.db.select,</i> <i>v.drape,</i> <i>v.univar,</i> <i>v.rast.stats,</i> <i>v.what.vect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek <br/> Hamish Bowman (interpolation)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.what.rast source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
