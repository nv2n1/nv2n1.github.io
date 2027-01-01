---
title: "v.vect.stats(1)"
name: "v-vect-stats"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-vect-stats/"
description: "v.vect.stats – Count points in areas, calculate statistics from point attributes."
---

<p><i></i><b>v.vect.stats</b> - Count points in areas, calculate statistics from point attributes.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database, univariate statistics, zonal statistics</p> <h2>SYNOPSIS</h2>
<p>v.vect.stats v.vect.stats --help v.vect.stats [-p] points=name areas=name [type=string[,string,...]] [points_layer=string] [points_cats=range] [points_where=sql_query] [areas_layer=string] [areas_cats=range] [areas_where=sql_query] [method=string] [points_column=name] [count_column=name] [stats_column=name] [separator=character] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print output to stdout, do not update attribute table <br/> First column is always area category</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>points</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of existing vector map with points <br/> Or data source for direct OGR access</dd> 
<dt><b>areas</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of existing vector map with areas <br/> Or data source for direct OGR access</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Feature type <br/> Input feature type <br/> Options: <i>point, centroid</i> <br/> Default: <i>point</i></dd> 
<dt><b>points_layer</b>=<i>string</i></dt> 
<dd>Layer number for points map <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>points_cats</b>=<i>range</i></dt> 
<dd>Category values for points map <br/> Example: 1,3,7-9,13</dd> 
<dt><b>points_where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword for points map <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>areas_layer</b>=<i>string</i></dt> 
<dd>Layer number for area map <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>areas_cats</b>=<i>range</i></dt> 
<dd>Category values for area map <br/> Example: 1,3,7-9,13</dd> 
<dt><b>areas_where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword for area map <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Method for aggregate statistics <br/> Options: <i>sum, average, median, mode, minimum, min_cat, maximum, max_cat, range, stddev, variance, diversity</i></dd> 
<dt><b>points_column</b>=<i>name</i></dt> 
<dd>Column name of points map to use for statistics <br/> Column of points map must be numeric</dd> 
<dt><b>count_column</b>=<i>name</i></dt> 
<dd>Column name to upload points count <br/> Column to hold points count, must be of type integer, will be created if not existing</dd> 
<dt><b>stats_column</b>=<i>name</i></dt> 
<dd>Column name to upload statistics <br/> Column to hold statistics, must be of type double, will be created if not existing</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.vect.stats</i> counts the number of points in vector map <i>points</i> falling into each area in vector map <i>areas</i>. Optionally statistics on point attributes in <i>points</i> are calculated for each area. The results are either uploaded to the attribute table of the vector map <i>areas</i> or printed to stdout.</p> <h3>Statistical methods</h3>
<p>Using numeric attribute values of all points falling into a given area, a new value is determined with the selected method. <i>v.vect.stats</i> can perform the following operations:</p>
<dl> 
<dt><b>sum</b> </dt> 
<dd>The sum of values.</dd> 
<dt><b>average</b> </dt> 
<dd>The average value of all point attributes (sum / count).</dd> 
<dt><b>median</b> </dt> 
<dd>The value found half-way through a list of the attribute values, when these are ranged in numerical order.</dd> 
<dt><b>mode</b> </dt> 
<dd>The most frequently occurring value.</dd> 
<dt><b>minimum</b> </dt> 
<dd>The minimum observed value.</dd> 
<dt><b>min_cat</b> </dt> 
<dd>The point category corresponding to the minimum observed value.</dd> 
<dt><b>maximum</b> </dt> 
<dd>The maximum observed value.</dd> 
<dt><b>max_cat</b> </dt> 
<dd>The point category corresponding to the maximum observed value.</dd> 
<dt><b>range</b> </dt> 
<dd>The range of the observed values.</dd> 
<dt><b>stddev</b> </dt> 
<dd>The statistical standard deviation of the attribute values.</dd> 
<dt><b>variance</b> </dt> 
<dd>The statistical variance of the attribute values.</dd> 
<dt><b>diversity</b> </dt> 
<dd>The number of different attribute values.</dd>
</dl> <h2>NOTES</h2>
<p>Points not falling into any area are ignored. Areas without category (no centroid attached or centroid without category) are ignored. If no points are falling into a given area, the point count is set to 0 (zero) and the statistics result to &quot;null&quot;.</p>
<p>The columns <i>count_column</i> and <i>stats_column</i> are created if not yet existing. If they do already exist, the <i>count_column</i> must be of type integer and the <i>stats_column</i> of type double precision.</p>
<p>In case that <i>v.vect.stats</i> complains about the <i>points_column</i> of the input points vector map not being numeric, the module <i>v.db.update</i> can be used to perform type casting, i.e. adding and populating an additional numeric column with the values type converted from string attributes to floating point numbers.</p> <h2>EXAMPLES</h2> <h3>Preparation for examples</h3>
<p>The subsequent examples are based on randomly sampled elevation data (North Carolina sample database): <br/>
</p>
<pre># work on map copy for attribute editing
g.copy vector=zipcodes_wake,myzipcodes_wake
# set computational region: extent of ZIP code map, raster pixels
# aligned to raster map
g.region vector=myzipcodes_wake align=elev_state_500m -p
#  generate random elevation points
r.random elev_state_500m vector=rand5000 n=5000
v.colors rand5000 color=elevation
# visualization
d.mon wx0
d.vect myzipcodes_wake -c
d.vect rand5000
</pre>
<p>These vector maps are used for the examples below.</p> <h3>Count points per polygon with printed output</h3>
<p><i>See above for the creation of the input maps.</i></p>
<p>Counting points per polygon, print results to terminal: <br/>
</p>
<pre>v.vect.stats points=rand5000 area=myzipcodes_wake -p
</pre> <h3>Count points per polygon with column update</h3>
<p><i>See above for the creation of the input maps.</i></p>
<p>Counting of points per polygon, with update of &quot;num_points&quot; column (will be automatically created): <br/>
</p>
<pre>v.vect.stats points=rand5000 area=myzipcodes_wake count_column=num_points
# verify result
v.db.select myzipcodes_wake column=ZIPCODE_,ZIPNAME,num_points
</pre> <h3>Average values of points in polygon with printed output</h3>
<p><i>See above for the creation of the input maps.</i></p>
<p>Calculation of average point elevation per ZIP code polygon, printed to terminal in comma separated style: <br/>
</p>
<pre># check name of point map column:
v.info -c rand5000
v.vect.stats points=rand5000 area=myzipcodes_wake \
  method=average points_column=value separator=comma -p
</pre> <h3>Average values of points in polygon with column update</h3>
<p><i>See above for the creation of the input maps.</i></p>
<p>Calculation of average point elevation per ZIP code polygon, with update of &quot;avg_elev&quot; column and counting of points per polygon, with update of &quot;num_points&quot; column (new columns will be automatically created): <br/>
</p>
<pre># check name of point map column:
v.info -c rand5000
v.vect.stats points=rand5000 area=myzipcodes_wake count_column=num_points \
  method=average points_column=value stats_column=avg_elev
# verify result
v.db.select myzipcodes_wake column=ZIPCODE_,ZIPNAME,avg_elev
</pre> <h3>Point statistics in a hexagonal grid</h3>
<p>The grid extent and size is influenced by the current computational region. The extent is based on the vector map <i>points_of_interest</i> from the basic North Carolina sample dataset. <br/>
</p>
<pre>g.region vector=points_of_interest res=2000 -pa
</pre>
<p>The hexagonal grid is created using the <i>v.mkgrid</i> module as a vector map based on the previously selected extent and size of the grid. <br/>
</p>
<pre>v.mkgrid map=hexagons -h
</pre>
<p>The <i>v.vect.stats</i> module counts the number of points and does one statistics on a selected column (here: <i>elev_m</i>). <br/>
</p>
<pre>v.vect.stats points=points_of_interest areas=hexagons method=average \
  points_column=elev_m count_column=count stats_column=average
</pre>
<p>User should note that some of the points may be outside the grid since the hexagons cannot cover all the area around the edges (the computational region extent needs to be enlarged if all points should be considered). The last command sets the vector map color table to viridis based on the count column. <br/>
</p>
<pre>v.colors map=hexagons use=attr column=average color=viridis
</pre><p>Point statistics in a hexagonal grid (count of points, average of values associated with point, standard deviation)</p> <h2>SEE ALSO</h2> <ul> <li><i>v.rast.stats</i> for zonal statistics of raster maps using vector zones (univariate statistics of a raster map),</li> <li><i>r.stats.zonal</i> for zonal statistics of raster map using raster zones (univariate statistics using two raster maps),</li> <li><i>v.what.vect</i> for querying one vector map by another,</li> <li><i>v.distance</i> for finding nearest features,</li> <li><i>r.distance</i> for computing distances between objects in raster maps,</li> <li><i>v.mkgrid</i> for creating vector grids to aggregate point data.</li>
</ul> <h2>AUTHOR</h2>
<p>Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.vect.stats source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
