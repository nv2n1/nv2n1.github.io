---
title: "t.rast.mapcalc(1)"
name: "t-rast-mapcalc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-mapcalc/"
description: "t.rast.mapcalc – Performs spatio-temporal mapcalc expressions on temporally sampled maps of space time raster datasets."
---

<p><i></i><b>t.rast.mapcalc</b> - Performs spatio-temporal mapcalc expressions on temporally sampled maps of space time raster datasets.</p> <h2>KEYWORDS</h2>
<p>temporal, algebra, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.mapcalc t.rast.mapcalc --help t.rast.mapcalc [-ns] inputs=name[,name,...] expression=string [method=name[,name,...]] [where=sql_query] output=name basename=basename [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Register Null maps</dd> 
<dt><b>-s</b></dt> 
<dd>Check the spatial topology of temporally related maps and process only spatially related maps</dd> 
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
<dt><b>inputs</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of the input space time raster datasets</dd> 
<dt><b>expression</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Spatio-temporal mapcalc expression</dd> 
<dt><b>method</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>The method to be used for sampling the input dataset <br/> Options: <i>start, during, overlap, contain, equal, follows, precedes</i> <br/> Default: <i>equal</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time raster dataset</dd> 
<dt><b>basename</b>=<i>basename</i> <b>[required]</b></dt> 
<dd>Basename for output raster maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r.mapcalc processes to run in parallel <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.mapcalc</i> performs spatio-temporal <i>mapcalc</i> expressions on maps of temporally sampled space time raster datasets (STRDS). Spatial and temporal operators and internal variables are available in the expression string. The description of the spatial operators, functions and internal variables is available in the <i>r.mapcalc</i> manual page. The temporal functions are described in detail below.</p>
<p>This module expects several parameters. All space time raster datasets that are referenced in the <i>mapcalc expression</i> must be listed in the <b>inputs</b> option. The <i>first</i> space time raster dataset that is listed as input will be used to temporally sample all other space time raster datasets. The temporal sampling method can be chosen using the <b>method</b> option. The order of the STRDS’s in the mapcalc expression can be different to the order of the STRDS’s in the input option. The resulting space time raster dataset must be specified in the <b>output</b> option together with the <b>basename</b> of generated raster maps that are registered in the resulting STRDS. Empty maps resulting from map-calculation are not registered by default. This behavior can be changed with the <b>-n</b> flag. The flag <b>-s</b> can be used to assure that only spatially related maps in the STRDS’s are processed. Spatially related means that temporally related maps overlap in their spatial extent.</p>
<p>The module <i>t.rast.mapcalc</i> supports parallel processing. The option <b>nprocs</b> specifies the number of processes that can be started in parallel.</p>
<p>A mapcalc expression must be provided to process the temporal sampled maps. Temporal internal variables are available in addition to the <i>r.mapcalc</i> spatial operators and functions:</p>
<p>The supported internal variables for relative and absolute time are:</p> <ul> <li><i>td()</i> - This internal variable represents the size of the current sample time interval in days and fraction of days for absolute time, and in relative units in case of relative time.</li> <li><i>start_time()</i> - This internal variable represents the time difference between the start time of the sample space time raster dataset and the start time of the current sample interval or instance. The time is measured in days and fraction of days for absolute time, and in relative units in case of relative time.</li> <li><i>end_time()</i> - This internal variable represents the time difference between the start time of the sample space time raster dataset and the end time of the current sample interval. The time is measured in days and fraction of days for absolute time, and in relative units in case of relative time. The end_time() will be represented by null() in case of a time instance.</li>
</ul> <p>The supported internal variables for the current sample interval or instance for absolute time are:</p> <ul> <li><i>start_doy()</i> - Day of year (doy) from the start time [1 - 366]</li> <li><i>start_dow()</i> - Day of week (dow) from the start time [1 - 7], the start of the week is Monday == 1</li> <li><i>start_year()</i> - The year of the start time [0 - 9999]</li> <li><i>start_month()</i> - The month of the start time [1 - 12]</li> <li><i>start_week()</i> - Week of year of the start time [1 - 54]</li> <li><i>start_day()</i> - Day of month from the start time [1 - 31]</li> <li><i>start_hour()</i> - The hour of the start time [0 - 23]</li> <li><i>start_minute()</i> - The minute of the start time [0 - 59]</li> <li><i>start_second()</i> - The second of the start time [0 - 59]</li> <li><i>end_doy()</i> - Day of year (doy) from the end time [1 - 366]</li> <li><i>end_dow()</i> - Day of week (dow) from the end time [1 - 7], the start of the week is Monday == 1</li> <li><i>end_year()</i> - The year of the end time [0 - 9999]</li> <li><i>end_month()</i> - The month of the end time [1 - 12]</li> <li><i>end_woy()</i> - Week of year (woy) of the end time [1 - 54]</li> <li><i>end_day()</i> - Day of month from the start time [1 - 31]</li> <li><i>end_hour()</i> - The hour of the end time [0 - 23]</li> <li><i>end_minute()</i> - The minute of the end time [0 - 59]</li> <li><i>end_second()</i> - The second of the end time [0 - 59].</li>
</ul><p>The <i>end_*</i> functions are represented by the null() internal variable in case of time instances.</p><h2>NOTES</h2>
<p>We will discuss the internal work of <i>t.rast.mapcalc</i> with an example. Imagine we have two STRDS as input, each one of monthly granularity. The first one <i>A</i> has 6 raster maps (a3 ... a8) with a temporal range from March to August. The second STRDS <i>B</i> has 12 raster maps (b1 ... b12) ranging from January to December. The value of the raster maps is the number of the month from their interval start time. Dataset <i>A</i> will be used to sample dataset <i>B</i> to create a dataset <i>C</i>. We want to add all maps with equal time stamps if the month of the start time is May or June, otherwise we multiply the maps. The command will look as follows:</p>

<pre>t.rast.mapcalc input=A,B output=C basename=c method=equal \
    expression=&quot;if(start_month() == 5 || start_month() == 6, (A + B), (A * B))&quot;
</pre>
<p>The resulting raster maps in dataset C can be listed with <i>t.rast.list</i>:</p>

<pre>name    start_time              min     max
c_1     2001-03-01 00:00:00     9.0     9.0
c_2     2001-04-01 00:00:00     16.0    16.0
c_3     2001-05-01 00:00:00     10.0    10.0
c_4     2001-06-01 00:00:00     12.0    12.0
c_5     2001-07-01 00:00:00     49.0    49.0
c_6     2001-08-01 00:00:00     64.0    64.0
</pre>
<p>Internally the spatio-temporal expression will be analyzed for each time interval of the sample dataset A, the temporal functions will be replaced by numerical values, the names of the space time raster datasets will be replaced by the corresponding raster maps. The final expression will be passed to <i>r.mapcalc</i>, resulting in 6 runs:</p>

<pre>r.mapcalc expression=&quot;c_1 = if(3 == 5 || 3 == 6, (a3 + b3), (a3 * b3))&quot;
r.mapcalc expression=&quot;c_2 = if(4 == 5 || 4 == 6, (a4 + b4), (a4 * b4))&quot;
r.mapcalc expression=&quot;c_3 = if(5 == 5 || 5 == 6, (a5 + b5), (a5 * b5))&quot;
r.mapcalc expression=&quot;c_4 = if(6 == 5 || 6 == 6, (a6 + b6), (a6 * b6))&quot;
r.mapcalc expression=&quot;c_5 = if(7 == 5 || 7 == 6, (a7 + b7), (a7 * b7))&quot;
r.mapcalc expression=&quot;c_6 = if(8 == 5 || 8 == 6, (a8 + b8), (a8 * b8))&quot;
</pre>
<p>Semantic labels present in the sample dataset A will be transferred to the output dataset.</p> <h2>EXAMPLES</h2>
<p>The following command creates a new space time raster dataset january_under_0 that will set to null all cells with temperature above zero in the January maps while keeping all the rest as in the original time series. This will change the maximum values of all January maps in the new STRDS as compared to the original one, tempmean_monthly. <br/>
</p>
<pre>t.rast.mapcalc input=tempmean_monthly output=january_under_0 basename=january_under_0 \
    expression=&quot;if(start_month() == 1 &amp;&amp; tempmean_monthly &gt; 0, null(), tempmean_monthly)&quot;
# print minimum and maximum only for January in the new strds
t.rast.list january_under_0 columns=name,start_time,min,max | grep 01-01
name|start_time|min|max
january_under_0_01|2009-01-01 00:00:00|-3.380823|-7e-06
january_under_0_13|2010-01-01 00:00:00|-5.266929|-0.000154
january_under_0_25|2011-01-01 00:00:00|-4.968747|-6.1e-05
january_under_0_37|2012-01-01 00:00:00|-0.534994|-0.014581
# print minimum and maximum only for January in the original strds,
# note that the maximum is different
t.rast.list tempmean_monthly columns=name,start_time,min,max | grep 01-01
2009_01_tempmean|2009-01-01 00:00:00|-3.380823|7.426054
2010_01_tempmean|2010-01-01 00:00:00|-5.266929|5.71131
2011_01_tempmean|2011-01-01 00:00:00|-4.968747|4.967295
2012_01_tempmean|2012-01-01 00:00:00|-0.534994|9.69511
</pre> <h3>Semantic label filtering</h3>
<p><i>t.rast.mapcalc</i> supports semantic label filtering similarly to <i>t.rast.list</i>. In example below a new STRDS will be created and filled by NDVI products. <br/>
</p>
<pre>t.rast.mapcalc inputs=test.S2_8,test.S2_4 output=ndvi basename=ndvi \
     expression=&quot;float(test.S2_8 - test.S2_4) / (test.S2_8 + test.S2_4)&quot;
</pre>
<p>For more information about semantic label concept see <i>i.band.library</i> module.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mapcalc,</i> <i>t.register,</i> <i>t.rast.list,</i> <i>t.info</i> <i></i></p>
<p>Temporal data processing Wiki</p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.mapcalc source code (history)</p>
<p>Latest change: Monday Jan 26 22:36:24 2026 in commit: bf4a2458c054e1dd45733777e5d87b4aec9558e5</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
