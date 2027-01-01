---
title: "t.rast.what(1)"
name: "t-rast-what"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-what/"
description: "t.rast.what – Sample a space time raster dataset at specific vector point coordinates and write the output to stdout using different layouts"
---

<p><i></i><b>t.rast.what</b> - Sample a space time raster dataset at specific vector point coordinates and write the output to stdout using different layouts</p> <h2>KEYWORDS</h2>
<p>temporal, sampling, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.what t.rast.what --help t.rast.what [-niv] [points=name] [coordinates=east,north] strds=name [output=name] [where=sql_query] [null_value=string] [separator=character] [order=string[,string,...]] [layout=string] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Output header row</dd> 
<dt><b>-i</b></dt> 
<dd>Use stdin as input and ignore coordinates and point option</dd> 
<dt><b>-v</b></dt> 
<dd>Show the category for vector points map</dd> 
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
<dt><b>points</b>=<i>name</i></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>coordinates</b>=<i>east,north</i></dt> 
<dd>Comma separated list of coordinates</dd> 
<dt><b>strds</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the input space time raster dataset</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for the output file or &quot;-&quot; in case stdout should be used <br/> Default: <i>-</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>order</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Sort the maps by category <br/> Options: <i>id, name, creator, mapset, creation_time, modification_time, start_time, end_time, north, south, west, east, min, max</i> <br/> Default: <i>start_time</i></dd> 
<dt><b>layout</b>=<i>string</i></dt> 
<dd>The layout of the output. One point per row (row), one point per column (col), all timsteps in one row (timerow) <br/> Options: <i>row, col, timerow</i> <br/> Default: <i>row</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r.what processes to run in parallel <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.what</i> is designed to sample space time raster datasets at specific point coordinates using r.what internally. The output of r.what is transformed to different output layouts. The output layouts can be specified using the <i>layout</i> option.</p>
<p>Three layouts can be specified:</p> <ul> <li><i>row</i> - Row order, one vector sample point value per row</li> <li><i>col</i> - Column order, create a column for each vector sample point of a single time step/raster layer</li> <li><i>timerow</i> - Time order, create a column for each time step, this order is the original <i>r.what</i> output, except that the column names are the timestamps</li>
</ul><p>Please have a look at the example to see the supported layouts.</p><p>This module is designed to run several instances of <i>r.what</i> to sample subsets of a space time raster dataset in parallel. Several intermediate text files will be created that are merged into a single file at the end of the processing.</p>
<p>Coordinates can be provided as vector map using the <i>points</i> option or as comma separated coordinate list with the <i>coordinates </i>option.</p>
<p>An output file can be specified using the <i>output</i> option. Stdout will be used if no output is specified or if the <i>output</i> option is set to &quot;-&quot;.</p> <h2>EXAMPLES</h2> <h3>Data preparation</h3>
<p>In the following examples we sample a space time raster dataset that contains 4 raster map layers. First we create the STRDS that will be sampled with <i>t.rast.what</i>. <br/>
</p>
<pre>g.region s=0 n=80 w=0 e=120 b=0 t=50 res=10
# Generate data
r.mapcalc expression=&quot;a_1 = 1&quot; -s
r.mapcalc expression=&quot;a_2 = 2&quot; -s
r.mapcalc expression=&quot;a_3 = 3&quot; -s
r.mapcalc expression=&quot;a_4 = 4&quot; -s
t.create type=strds output=A title=&quot;A test&quot; descr=&quot;A test&quot;
t.register -i type=raster input=A maps=a_1,a_2,a_3,a_4 \
    start=’1990-01-01’ increment=&quot;1 month&quot;
</pre> <h3>Example 1</h3>
<p>The first approach uses text coordinates as input and stdout as output, the layout is one coordinate(point per column: <br/>
</p>
<pre>t.rast.what strds=A coordinates=&quot;115,36,79,45&quot; layout=col -n
start|end|115.0000000000;36.0000000000|79.0000000000;45.0000000000
1990-01-01 00:00:00|1990-02-01 00:00:00|1|1
1990-02-01 00:00:00|1990-03-01 00:00:00|2|2
1990-03-01 00:00:00|1990-04-01 00:00:00|3|3
1990-04-01 00:00:00|1990-05-01 00:00:00|4|4
</pre> <h3>Example 2</h3>
<p>A vector map layer can be used as input to sample the STRDS. All three available layouts are demonstrated using the vector map for sampling. <br/>
</p>
<pre># First create the vector map layer based on random points
v.random output=points n=3 seed=1
# Row layout using a text file as output
t.rast.what strds=A points=points output=result.txt layout=row -n
cat result.txt
115.0043586274|36.3593955783|1990-01-01 00:00:00|1990-02-01 00:00:00|1
115.0043586274|36.3593955783|1990-02-01 00:00:00|1990-03-01 00:00:00|2
115.0043586274|36.3593955783|1990-03-01 00:00:00|1990-04-01 00:00:00|3
115.0043586274|36.3593955783|1990-04-01 00:00:00|1990-05-01 00:00:00|4
79.6816763826|45.2391522853|1990-01-01 00:00:00|1990-02-01 00:00:00|1
79.6816763826|45.2391522853|1990-02-01 00:00:00|1990-03-01 00:00:00|2
79.6816763826|45.2391522853|1990-03-01 00:00:00|1990-04-01 00:00:00|3
79.6816763826|45.2391522853|1990-04-01 00:00:00|1990-05-01 00:00:00|4
97.4892579600|79.2347263950|1990-01-01 00:00:00|1990-02-01 00:00:00|1
97.4892579600|79.2347263950|1990-02-01 00:00:00|1990-03-01 00:00:00|2
97.4892579600|79.2347263950|1990-03-01 00:00:00|1990-04-01 00:00:00|3
97.4892579600|79.2347263950|1990-04-01 00:00:00|1990-05-01 00:00:00|4
# Column layout order using stdout as output
t.rast.what strds=A points=points layout=col -n
start|end|115.0043586274;36.3593955783|79.6816763826;45.2391522853|97.4892579600;79.2347263950
1990-01-01 00:00:00|1990-02-01 00:00:00|1|1|1
1990-02-01 00:00:00|1990-03-01 00:00:00|2|2|2
1990-03-01 00:00:00|1990-04-01 00:00:00|3|3|3
1990-04-01 00:00:00|1990-05-01 00:00:00|4|4|4
# Timerow layout, one time series per row
# using the where statement to select a subset of the STRDS
# and stdout as output
t.rast.what strds=A points=points \
    where=&quot;start_time &gt;= ’1990-03-01’&quot; layout=timerow -n
x|y|1990-03-01 00:00:00;1990-04-01 00:00:00|1990-04-01 00:00:00;1990-05-01 00:00:00
115.004358627375|36.3593955782903|3|4
79.681676382576|45.2391522852909|3|4
97.4892579600048|79.2347263950131|3|4
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.mask</i> <i>r.neighbors,</i> <i>r.what,</i> <i>t.info,</i> <i>t.rast.aggregate.ds,</i> <i>t.rast.extract,</i> <i>v.what.strds</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.what source code (history)</p>
<p>Latest change: Thursday Jun 26 10:38:43 2025 in commit: a7bb103537dc5179757a05844431d87018688326</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
