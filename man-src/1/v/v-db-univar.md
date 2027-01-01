---
title: "v.db.univar(1)"
name: "v-db-univar"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-univar/"
description: "v.db.univar – Calculates univariate statistics on selected table column for a GRASS vector map."
---

<p><i></i><b>v.db.univar</b> - Calculates univariate statistics on selected table column for a GRASS vector map.</p> <h2>KEYWORDS</h2>
<p>vector, statistics, attribute table</p> <h2>SYNOPSIS</h2>
<p>v.db.univar v.db.univar --help v.db.univar [-eg] map=name [layer=string] column=name [where=sql_query] [percentile=float[,float,...]] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Extended statistics (quartiles and 90th percentile)</dd> 
<dt><b>-g</b></dt> 
<dd>Print stats in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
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
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column on which to calculate statistics (must be numeric)</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>percentile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Percentile to calculate (requires extended statistics flag) <br/> Options: <i>0-100</i> <br/> Default: <i>90</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json, shell</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>shell</b>: Shell script style for Bash eval</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.univar</i> calculates basic univariate statistics for numeric attributes in a vector attribute table. It will calculate minimum, maximum, range, mean, standard deviation, variance, coefficient of variation, quartiles, median, and 90th percentile.</p>
<p><i>v.db.univar</i> uses <i>db.univar</i> which in turn uses <i>db.select</i> to get the attribute values on which it calculates the statistics. This means that statistics are calculated based on the entries in the attribute table, not based on the features in the map. One attribute value is read from each line in the attribute table, whether there are no, one or several features with the category value referenced by that line, or whether any features have more than one category value. For feature-based, instead of attribute table-based, univariate statistics on attributes see v.univar.</p> <h2>NOTES</h2>
<p>A database connection must be defined for the selected vector layer.</p> <h2>EXAMPLES</h2> <h3>Univariate statistics on attribute table column</h3>
<p>In this example, the 30 years precipitation data table is statistically analysed (North Carolina sample dataset) and univariate statistics performed: <br/>
</p>
<pre># show columns of attribute table connected to precipitation map
v.info -c precip_30ynormals
# univariate statistics on 30 years annual precipitation in NC
v.db.univar precip_30ynormals column=annual
 Number of values: 136
 Minimum: 947.42
 Maximum: 2329.18
 Range: 1381.76
 Mean: 1289.31147058823
 [...]
</pre> <h3>Univariate statistics on randomly sampled data points</h3>
<p>In this example, random points are sampled from the elevation map (North Carolina sample dataset) and univariate statistics performed: <br/>
</p>
<pre>g.region raster=elevation -p
v.random output=samples n=100
v.db.addtable samples column=&quot;heights double precision&quot;
v.what.rast samples raster=elevation column=heights
v.db.select samples
v.db.univar samples column=heights
</pre> <h3>JSON output</h3>
<p>This uses the JSON output of the module which is passed using a pipe (in Bash or other unix-like shell) to the <i>jq</i> tool which selects just the relevant statistic. <br/>
</p>
<pre>v.db.univar precip_30ynormals column=annual format=json | jq .statistics.mean
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.univar,</i> <i>r.univar,</i> <i>v.univar,</i> <i>db.select,</i> <i>d.vect.thematic,</i> <i>v.random</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Barton, Arizona State University</p>
<p>and authors of <i>r.univar.sh</i> (Markus Neteler et al.)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.univar source code (history)</p>
<p>Latest change: Saturday Feb 14 00:16:26 2026 in commit: ae1ae67e52b94c5cef185fac50aa33b38a56875f</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
