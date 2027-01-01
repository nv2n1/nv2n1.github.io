---
title: "t.rast.univar(1)"
name: "t-rast-univar"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-univar/"
description: "t.rast.univar – Calculates univariate statistics from the non-null cells for each registered raster map of a space time raster dataset."
---

<p><i></i><b>t.rast.univar</b> - Calculates univariate statistics from the non-null cells for each registered raster map of a space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, statistics, raster, time, parallel</p> <h2>SYNOPSIS</h2>
<p>t.rast.univar t.rast.univar --help t.rast.univar [-eru] input=name [zones=name] [nprocs=integer] [output=name] [percentile=float[,float,...]] [where=sql_query] [region_relation=string] [separator=character] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Calculate extended statistics</dd> 
<dt><b>-r</b></dt> 
<dd>Use the raster map regions for univar statistical calculation instead of the current region</dd> 
<dt><b>-u</b></dt> 
<dd>Suppress printing of column names</dd> 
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
<dd>Name of the input space time raster dataset</dd> 
<dt><b>zones</b>=<i>name</i></dt> 
<dd>Raster map used for zoning, must be of type CELL</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file</dd> 
<dt><b>percentile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Percentile to calculate (requires extended statistics flag) <br/> Options: <i>0-100</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>region_relation</b>=<i>string</i></dt> 
<dd>Process only maps with this spatial relation to the current computational region <br/> Options: <i>overlaps, contains, is_contained</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator character between the output columns <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.univar</i> calculates univariate statistics from the non-null cells for each registered raster map of a space time raster dataset.</p>
<p>By default it returns the name of the map, the semantic label of the map, the start and end date of the map and the following values: mean, minimum and maximum vale, mean_of_abs, standard deviation, variance, coeff_var, number of null cells, total number of cells.</p>
<p>Using the <i>e</i> flag it can calculate also extended statistics: first quartile, median value, third quartile and percentile 90.</p>
<p>If a <i>zones</i> raster map is provided, statistics are computed for each zone (category) in that input raster map. The <i>zones</i> option does not support space time raster datasets (STRDS) but only a single, static raster map.</p>
<p>Space time raster datasets may contain raster maps with varying spatial extent like for example series of scenes of satellite images. With the <i>region_relation</i> option, computations can be limited to maps of the space time raster dataset that have a given spatial relation to the current computational region. Supported spatial relations are:</p> <ul> <li>&quot;overlaps&quot;: process only maps that spatially overlap (&quot;intersect&quot;) with the current computational region</li> <li>&quot;is_contained&quot;: process only maps that are fully within the current computational region</li> <li>&quot;contains&quot;: process only maps that contain (fully cover) the current computational region</li>
</ul> <h2>EXAMPLE</h2>
<p>Obtain the univariate statistics for the raster space time dataset &quot;tempmean_monthly&quot; (precision reduced to 2 decimals in this example): <br/>
</p>
<pre>t.rast.univar -e tempmean_monthly
id|start|end|mean|min|max|mean_of_abs|stddev|variance|coeff_var|sum|null_cells|cells|first_quartile|median|third_quartile|percentile_90
2009_01_tempmean@climate_2009_2012|2009-01-01 00:00:00|2009-02-01 00:00:00|3.90|-3.38|7.43|3.95|1.79|3.20|45.91|1977967.31|503233|1010600|2.80|3.92|5.21|6.23
2009_02_tempmean@climate_2009_2012|2009-02-01 00:00:00|2009-03-01 00:00:00|5.91|-1.82|8.01|5.92|1.63|2.65|27.53|2999555.60|503233|1010600|5.44|6.26|7.07|7.48
...
2012_11_tempmean@climate_2009_2012|2012-11-01 00:00:00|2012-12-01 00:00:00|8.03|1.79|10.91|8.03|1.32|1.73|16.41|4072472.77|503233|1010600|7.49|8.13|8.96|9.48
2012_12_tempmean@climate_2009_2012|2012-12-01 00:00:00|2013-01-01 00:00:00|8.71|1.76|11.98|8.71|1.72|2.95|19.74|4418403.77|503233|1010600|7.84|8.95|9.99|10.67
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.info</i> <i>t.create,</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture <br/> Stefan Blumentrath (support for zones, parallel processing, and spatial relations)</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.univar source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
