---
title: "v.rast.stats(1)"
name: "v-rast-stats"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-rast-stats/"
description: "v.rast.stats – Calculates univariate statistics from a raster map based on a vector map and uploads statistics to new attribute columns."
---

<p><i></i><b>v.rast.stats</b> - Calculates univariate statistics from a raster map based on a vector map and uploads statistics to new attribute columns.</p> <h2>KEYWORDS</h2>
<p>vector, statistics, raster, univariate statistics, zonal statistics, sampling, querying</p> <h2>SYNOPSIS</h2>
<p>v.rast.stats v.rast.stats --help v.rast.stats [-cd] map=name [layer=string] [type=string[,string,...]] [where=sql_query] raster=name[,name,...] column_prefix=string[,string,...] [method=string[,string,...]] [percentile=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Continue if upload column(s) already exist</dd> 
<dt><b>-d</b></dt> 
<dd>Create densified lines (default: thin lines) <br/> All cells touched by the line will be set, not only those on the render path</dd> 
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
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,boundary,centroid,area</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>raster</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input raster map to calculate statistics from</dd> 
<dt><b>column_prefix</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Column prefix for new attribute columns</dd> 
<dt><b>method</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>The methods to use <br/> Options: <i>number, null_cells, minimum, maximum, range, average, stddev, variance, coeff_var, sum, first_quartile, median, third_quartile, percentile</i> <br/> Default: <i>number,null_cells,minimum,maximum,range,average,stddev,variance,coeff_var,sum,first_quartile,median,third_quartile,percentile</i></dd> 
<dt><b>percentile</b>=<i>integer</i></dt> 
<dd>Percentile to calculate <br/> Options: <i>0-100</i> <br/> Default: <i>90</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.rast.stats</i> calculates basic univariate statistics from a raster map only for the parts covered by the specified vector map. The vector map will be rasterized according to the raster map resolution. Then univariate statistics are calculated per vector category (cat) from the raster map and the results uploaded to the vector map attribute table. A new column is generated in the attribute table for each statistic requested in <b>method</b> (if not already present).</p>
<p>The univariate statistics include the number of raster cells counted, the number of raster NULL cells counted, minimum and maximum cell values, range, average, standard deviation, variance, coefficient of variation, sum, first quartile, median, third quartile, and percentile.</p> <h2>NOTES</h2>
<p><i>v.rast.stats</i> is only meaningful for lines or polygons.</p>
<p>The module may take a long time to run if the raster region contains a large number of cells. In this case the <b>--verbose</b> flag may be used to track progress.</p>
<p>The script stops if a (prefixed) upload column is already present in the vector map attribute table, unless otherwise instructed with the <b>-c</b> continue flag. The column prefix will be separated from the statistic name with an underscore. For example with a prefix of &quot;elev&quot; the sum column will be named elev_sum.</p>
<p>If a DBF database is being used, note that column names are restricted by the DBF specification to 10 characters. Therefore it is advised to be economical in the use of the column prefix when using DBF as any additional characters will be chopped off.</p>
<p>The script internally aligns the raster grid cells to the grid of the first input raster map.</p>
<p>If an area has several categories in the selected layer (equivalent to overlapping polygons in Simple Features), only one category will be kept during the rasterization process. Statistics for the skipped categories will thus be partial.</p>
<p>For example, if there are three areas: area 1 with cat 1, area 2 with cat 2, area 3 with cats 1, 2. Only one category value of area 3 will be used for rasterization, the other category value will be skipped. Thus statistics for the used category value will be complete, while statistics for the skipped category value will be incomplete.</p>
<p>Large amounts of system memory can be used when extended statistics (<i>first_quartile,median,third_quartile,percentile </i>) are being requested with a very large region setting. If the region is too large the module should display memory allocation errors. Basic statistics can be calculated using any size input region.</p> <h2>EXAMPLES</h2>
<p>Example to upload DEM statistics to ZIP codes vector map (North Carolina sample dataset): <br/>
</p>
<pre>g.copy vect=zipcodes_wake,myzipcodes_wake
# set computational region to DEM:
g.region raster=elevation -p
# calculate selected DEM statistics, upload to vector map table:
v.rast.stats myzipcodes_wake raster=elevation \
  column_prefix=elev method=minimum,maximum,average,range,stddev,percentile \
  percentile=95
# verify results:
v.info -c myzipcodes_wake
v.db.select myzipcodes_wake
v.univar myzipcodes_wake column=elev_range type=centroid
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.univar,</i> <i>v.univar,</i> <i>v.vect.stats,</i> <i>v.what.rast,</i> <i>v.what.rast3,</i> <i>v.what.vect</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler, CEA (for the EDEN EU/FP6 Project)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.rast.stats source code (history)</p>
<p>Latest change: Thursday Aug 21 13:31:24 2025 in commit: 5626d00f2e1911bc29cd35b3ee853a72e5ab523c</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
