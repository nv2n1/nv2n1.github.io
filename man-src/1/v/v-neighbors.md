---
title: "v.neighbors(1)"
name: "v-neighbors"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-neighbors/"
description: "v.neighbors – Neighborhood analysis tool for vector point maps. Makes each cell value a function of the attribute values assigned to the vector points or centroids in a radius around it, and stores new cell values in..."
---

<p><i></i><b>v.neighbors</b> - Neighborhood analysis tool for vector point maps. <br/> Makes each cell value a function of the attribute values assigned to the vector points or centroids in a radius around it, and stores new cell values in an output raster map.</p> <h2>KEYWORDS</h2>
<p>vector, algebra, statistics, raster, aggregation</p> <h2>SYNOPSIS</h2>
<p>v.neighbors v.neighbors --help v.neighbors input=name [layer=string] output=name method=string size=float [points_column=name] [cats=range] [where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name for output raster map</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Method for aggregate statistics (count if non given) <br/> Options: <i>count, sum, average, median, mode, minimum, maximum, range, stddev, variance, diversity</i> <br/> Default: <i>count</i></dd> 
<dt><b>size</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Neighborhood diameter in map units</dd> 
<dt><b>points_column</b>=<i>name</i></dt> 
<dd>Column name of points map to use for statistics <br/> Column of points map must be numeric</dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd>
</dl><h2>DESCRIPTION</h2>
<p>This module makes each cell value a function of the attribute values assigned to the vector points or centroids in an area around the cell with a diameter of <i>size</i> around it, and stores the new cell values in the <i>output</i> raster map layer. By default, the module just counts the number of points. The user can also choose amongst a variety of aggregate statistics using the parameter <i>method</i>. These statistics are calculated on the attributes in the <i>point_column</i>. Using the usual <i>cats</i> and <i>where</i> parameters the user can chose to take only a subset of the points into account.</p>
<p>Note that <i>size</i> is defined as the diameter, and so has to be twice the wanted search radius, and that the module works within the current computational region which can be adjusted using g.region. If the vector map falls completely outside the current region, the module will stop with an error.</p> <h2>EXAMPLE</h2>
<p>Count the number of schools for a given grid (North Carolina sample dataset): <br/>
</p>
<pre>g.region vector=schools_wake res=100 -p -a
v.neighbors input=schools_wake output=schools_wake_3000m method=count size=3000
d.mon wx0
d.rast schools_wake_3000m
d.vect schools_wake
</pre>
<p>The result gives for each grid cell the number of points (here: schools) not farther than 1500 meter away (half of the given <i>size</i> value) from the respective cell center.</p>
<p>Calculate the mean capacity of schools for the same grid: <br/>
</p>
<pre>v.neighbors input=schools_wake output=schools_capacity point_column=CAPACITYTO \
            method=average size=3000
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.neighbors,</i> <i>v.vect.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, <br/> Moritz Lennert</p> <h2>SOURCE CODE</h2>
<p>Available at: v.neighbors source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
