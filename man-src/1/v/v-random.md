---
title: "v.random(1)"
name: "v-random"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-random/"
description: "v.random – Generates random 2D/3D vector points."
---

<p><i></i><b>v.random</b> - Generates random 2D/3D vector points.</p> <h2>KEYWORDS</h2>
<p>vector, sampling, statistics, random, point pattern, stratified random sampling, level1</p> <h2>SYNOPSIS</h2>
<p>v.random v.random --help v.random [-zab] output=name npoints=integer [restrict=name] [layer=string] [cats=range] [where=sql_query] [zmin=float] [zmax=float] [seed=integer] [column=name] [column_type=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Create 3D output</dd> 
<dt><b>-a</b></dt> 
<dd>Generate n points for each individual area (requires restrict parameter)</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>npoints</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of points to be created</dd> 
<dt><b>restrict</b>=<i>name</i></dt> 
<dd>Name of input vector map <br/> Restrict points to areas in input vector</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>zmin</b>=<i>float</i></dt> 
<dd>Minimum z height (needs -z flag or column name) <br/> Default: <i>0.0</i></dd> 
<dt><b>zmax</b>=<i>float</i></dt> 
<dd>Maximum z height (needs -z flag or column name) <br/> Default: <i>0.0</i></dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed value for the random number generator <br/> Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.</dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of column for z values <br/> Writes z values to column</dd> 
<dt><b>column_type</b>=<i>string</i></dt> 
<dd>Type of column for z values <br/> Options: <i>integer, double precision</i> <br/> Default: <i>double precision</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.random</i> randomly generates vector points within the current region using the selected random number generator.</p>
<p><i>v.random</i> can generate also 3D vector points or write random value to the attribute table. Point height range or attribute value range is controlled by specifying <b>zmin</b> and <b>zmax</b> options. Both z values are included in range (<i>zmin &lt;= z &lt;=</i> <i>zmax</i>). Generated random attribute value type can be controlled by <b>column_type</b>. Use <i>integer</i> column type for integers and <i>double precision</i> for floating point numbers. Integer values are calculated by rounding random floating point number.</p>
<p>To produce repeatable results a random seed can be set using the option <b>seed</b>.</p> <h3>Restriction to vector areas</h3>
<p>If an <b>restrict</b> vector map with areas is specified, the location of random points is restricted to the selected areas. By default, the requested number of points are distributed across all areas.</p>
<p>If the <b>-a</b> flag is given, the requested number of points is generated for each individual area. For example, if 20 points should be generated and the input map has 100 individual areas, 2000 points will be generated in total.</p>
<p>Attributes attached to <b>restrict</b> vector map are also transferred if the <b>layer</b> parameter is defined &gt; 0, see <i>example</i> below.</p> <h2>NOTES</h2>
<p>Importantly, attributes will only be transferred if <b>layer</b> &gt; 0 (e.g., layer=1).</p> <h2>EXAMPLES</h2>
<p>All examples are based on the North Carolina sample dataset.</p> <h3>Generating random points in 2D</h3>
<p>Generate 20 random points with binary attributes (only 0 or 1): <br/>
</p>
<pre>v.random output=binary_random npoints=20 zmin=0 zmax=1 column=’binary’
v.db.select binary_random
cat|binary
1|0.63495
2|0.233421
3|0.489302
4|0.748264
5|0.505556
6|0.32975
[...]
v.univar -d binary_random
Calculating geometric distances between 20 primitives...
[...]
minimum: 148.515
maximum: 16572.8
[...]
</pre> <h3>Generating random points in 2D with binary attributes</h3>
<p>Generate 20 random points with binary attributes (only 0 or 1): <br/>
</p>
<pre>v.random output=binary_random npoints=20 zmin=0 zmax=1 column=’binary’ column_type=integer
v.db.select binary_random
cat|binary
1|0
2|0
3|0
4|0
5|1
6|0
[...]
</pre> <h3>Generating random points in 3D</h3>
<p>Generate 20 random 3D points using a specific random seed: <br/>
</p>
<pre>v.random seed=52 output=height_random npoints=40 zmin=110 zmax=170 -z
v.univar -d height_random
Calculating geometric distances between 40 primitives...
[...]
minimum: 334.889
maximum: 18351.9
range: 18017
sum: 5.38425e+06
mean: 7266.2
mean of absolute values: 7266.2
population standard deviation: 3563.95
[...]
skewness: 0.34703
</pre>
<p>Random points with different X, Y, and Z coordinates</p> <h3>Generating random points in selected areas</h3>
<p>Generate 3 random points only in selected areas (&quot;RALEIGH&quot; related ZIP code areas): <br/>
</p>
<pre>v.random restrict=zipcodes_wake output=zipcodes_local_random_n3 npoints=3 where=&quot;ZIPNAME = ’RALEIGH’&quot; -a
# visualization
d.mon wx0
d.vect zipcodes_wake
d.vect zipcodes_wake fcolor=yellow where=&quot;ZIPNAME = ’RALEIGH’&quot;
d.vect zipcodes_local_random_n3 color=red icon=basic/circle
</pre><p><i>Fixed number of random points generated in selected areas</i></p> <h3>Generating random adjacent areas</h3>
<p>To generate random adjacent areas, first the centroids are generated as points, then a triangulation is run (North Carolina sample dataset: <br/>
</p>
<pre>g.region vector=nc_state
v.random output=randpoints6k npoints=6000
v.voronoi input=randpoints6k output=randareas6k
v.info -t randareas6k
v.category randareas6k option=print
# plot vector areas
d.mon wx0
d.vect randareas6k -c
</pre>
<p>Random adjacent areas from random points (here: used as centroids)</p>
<p>To eventually obtain isolated areas, selected areas can be extracted with <i>v.extract</i>.</p>
<p>These vector areas can also be rasterized: <br/>
</p>
<pre># rasterize areas
# note: rastermaps must result in at least 6k pixel in this example
g.region vector=nc_state res=500 -p -a
v.to.rast randareas6k out=randareas6k use=cat
r.colors randareas6k color=random
d.rast randareas6k
</pre> <h3>Random sampling from raster map</h3>
<p>Generate 20 random samples from a raster map: <br/>
</p>
<pre>g.region -p raster=elevation
v.random output=random_samples npoints=20
v.db.addtable map=random_samples columns=’cat INTEGER, sample DOUBLE PRECISION’
v.what.rast map=random_samples raster=elevation column=sample
v.db.select random_samples
cat|sample
1|103.9935
2|129.1266
3|96.01388
[...]
</pre> <h3>Random sampling from vector map</h3>
<p>Generate 20 random points and sample attribute data from geology (vector) map: <br/>
</p>
<pre>g.region -p vector=geology
v.random output=random_samples npoints=20
v.db.addtable map=random_samples columns=’cat integer, geology varchar(100)’
v.what.vect map=random_samples column=geology query_map=geology query_layer=1 query_column=GEO_NAME
v.db.select random_samples
cat|geology
1|PzZm
2|
3|Zatm
[...]
</pre> <h3>Stratified random sampling: Random sampling from vector map by attribute</h3>
<p>Generate 20 random points restricted to forested areas: <br/>
</p>
<pre>g.region -p raster=landclass96
r.to.vect -v input=landclass96 output=landclass96 type=area
v.random restrict=landclass96 output=random_samples npoints=20 where=&quot;label = ’forest’&quot; layer=1
v.db.select map=random_samples
cat|landclass96_cat|landclass96_label
1|5|forest
2|5|forest
3|5|forest
...
</pre>
<p>Random points only sampled in forested areas (stratified random sampling)</p> <h3>Stratified random sampling: Random sampling from vector map with spatial constraints</h3>
<p>Generating n points for each individual area: in this example two random points in each water body: <br/>
</p>
<pre>g.region -p raster=landclass96
r.to.vect -v input=landclass96 output=landclass96 type=area
v.random restrict=landclass96 output=random_samples npoints=2 where=&quot;label = ’water’&quot; layer=1 -a
</pre>
<p>Two random points sampled in each individual water body (stratified random sampling)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.random,</i> <i>v.db.addtable,</i> <i>v.perturb,</i> <i>v.sample,</i> <i>v.univar,</i> <i>v.what.rast,</i> <i>v.what.vect</i> <i></i></p>
<p>SQL support in GRASS</p> <h2>AUTHOR</h2>
<p>James Darrell McCauley &lt;darrell@mccauley-usa.com&gt;, <br/> when he was at: Agricultural Engineering Purdue University</p> <h2>SOURCE CODE</h2>
<p>Available at: v.random source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
