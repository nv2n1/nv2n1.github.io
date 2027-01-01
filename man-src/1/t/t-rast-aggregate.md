---
title: "t.rast.aggregate(1)"
name: "t-rast-aggregate"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-aggregate/"
description: "t.rast.aggregate – Aggregates temporally the maps of a space time raster dataset by a user defined granularity."
---

<p><i></i><b>t.rast.aggregate</b> - Aggregates temporally the maps of a space time raster dataset by a user defined granularity.</p> <h2>KEYWORDS</h2>
<p>temporal, aggregation, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.aggregate t.rast.aggregate --help t.rast.aggregate [-n] input=name output=name basename=string [suffix=name] granularity=string method=string [offset=integer] [nprocs=integer] [file_limit=integer] [sampling=name[,name,...]] [where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Register Null maps</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time raster dataset</dd> 
<dt><b>basename</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename of the new generated output maps <br/> Either a numerical suffix or the start time (s-flag) separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>suffix</b>=<i>name</i></dt> 
<dd>Suffix to add at basename: set ’gran’ for granularity, ’time’ for the full time format, ’num’ for numerical suffix with a specific number of digits (default %%05) <br/> Default: <i>gran</i></dd> 
<dt><b>granularity</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Aggregation granularity, format absolute time &quot;x years, x months, x weeks, x days, x hours, x minutes, x seconds&quot; or an integer value for relative time</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Aggregate operation to be performed on the raster maps <br/> Options: <i>average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, quart1, quart3, perc90, quantile, skewness, kurtosis</i> <br/> Default: <i>average</i></dd> 
<dt><b>offset</b>=<i>integer</i></dt> 
<dd>Offset that is used to create the output map ids, output map id is generated as: basename_ (count + offset) <br/> Default: <i>0</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r.series processes to run in parallel <br/> Default: <i>1</i></dd> 
<dt><b>file_limit</b>=<i>integer</i></dt> 
<dd>The maximum number of open files allowed for each r.series process <br/> Default: <i>1000</i></dd> 
<dt><b>sampling</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>The method to be used for sampling the input dataset <br/> Options: <i>equal, overlaps, overlapped, starts, started, finishes, finished, during, contains</i> <br/> Default: <i>contains</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.aggregate</i> temporally aggregates space time raster datasets by a specific temporal granularity. This module support <i>absolute</i> and <i>relative time</i>. The temporal granularity of absolute time can be <i>seconds, minutes, hours, days, weeks,</i> <i>months</i> or <i>years</i>. Mixing of granularities eg. &quot;1 year, 3 months 5 days&quot; is not supported. In case of relative time the temporal unit of the input space time raster dataset is used. The granularity must be specified with an integer value.</p>
<p>This module is sensitive to the current region and mask settings, hence spatial extent and spatial resolution. In case the registered raster maps of the input space time raster dataset have different spatial resolutions, the default nearest neighbor resampling method is used for runtime spatial aggregation.</p> <h2>NOTES</h2>
<p>The raster module <i>r.series</i> is used internally. Hence all aggregate methods of <i>r.series</i> are supported. See the r.series manual page for details.</p>
<p>This module will shift the start date for each aggregation process depending on the provided temporal granularity. The following shifts will performed:</p> <ul> <li><i>granularity years</i>: will start at the first of January, hence 14-08-2012 00:01:30 will be shifted to 01-01-2012 00:00:00</li> <li><i>granularity months</i>: will start at the first day of a month, hence 14-08-2012 will be shifted to 01-08-2012 00:00:00</li> <li><i>granularity weeks</i>: will start at the first day of a week (Monday), hence 14-08-2012 01:30:30 will be shifted to 13-08-2012 01:00:00</li> <li><i>granularity days</i>: will start at the first hour of a day, hence 14-08-2012 00:01:30 will be shifted to 14-08-2012 00:00:00</li> <li><i>granularity hours</i>: will start at the first minute of a hour, hence 14-08-2012 01:30:30 will be shifted to 14-08-2012 01:00:00</li> <li><i>granularity minutes</i>: will start at the first second of a minute, hence 14-08-2012 01:30:30 will be shifted to 14-08-2012 01:30:00</li>
</ul> <p>The specification of the temporal relation between the aggregation intervals and the raster map layers is always formulated from the aggregation interval viewpoint. Hence, the relation <i>contains</i> has to be specified to aggregate map layer that are temporally located in an aggregation interval.</p>
<p>Parallel processing is supported in case that more than one interval is available for aggregation computation. Internally several <i>r.series</i> modules will be started, depending on the number of specified parallel processes (<i>nprocs</i>) and the number of intervals to aggregate.</p> <h2>EXAMPLES</h2> <h3>Aggregation of monthly data into yearly data</h3>
<p>In this example the user is going to aggregate monthly data into yearly data, running: <br/>
</p>
<pre>t.rast.aggregate input=tempmean_monthly output=tempmean_yearly \
                 basename=tempmean_year \
                 granularity=&quot;1 years&quot; method=average
t.support input=tempmean_yearly \
          title=&quot;Yearly precipitation&quot; \
          description=&quot;Aggregated precipitation dataset with yearly resolution&quot;
t.info tempmean_yearly
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ tempmean_yearly@climate_2000_2012
 | Name: ...................... tempmean_yearly
 | Mapset: .................... climate_2000_2012
 | Creator: ................... lucadelu
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-27 10:25:21.243319
 | Modification time:.......... 2014-11-27 10:25:21.862136
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2009-01-01 00:00:00
 | End time:................... 2013-01-01 00:00:00
 | Granularity:................ 1 year
 | Temporal type of maps:...... interval
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 320000.0
 | South:...................... 10000.0
 | East:.. .................... 935000.0
 | West:....................... 120000.0
 | Top:........................ 0.0
 | Bottom:..................... 0.0
 +-------------------- Metadata information ----------------------------------+
 | Raster register table:...... raster_map_register_514082e62e864522a13c8123d1949dea
 | North-South resolution min:. 500.0
 | North-South resolution max:. 500.0
 | East-west resolution min:... 500.0
 | East-west resolution max:... 500.0
 | Minimum value min:.......... 7.370747
 | Minimum value max:.......... 8.81603
 | Maximum value min:.......... 17.111387
 | Maximum value max:.......... 17.915511
 | Aggregation type:........... average
 | Number of registered maps:.. 4
 |
 | Title: Yearly precipitation
 | Monthly precipitation
 | Description: Aggregated precipitation dataset with yearly resolution
 | Dataset with monthly precipitation
 | Command history:
 | # 2014-11-27 10:25:21
 | t.rast.aggregate input=&quot;tempmean_monthly&quot;
 |     output=&quot;tempmean_yearly&quot; basename=&quot;tempmean_year&quot; granularity=&quot;1 years&quot;
 |     method=&quot;average&quot;
 |
 | # 2014-11-27 10:26:21
 | t.support input=tempmean_yearly \
 |        title=&quot;Yearly precipitation&quot; \
 |        description=&quot;Aggregated precipitation dataset with yearly resolution&quot;
 +----------------------------------------------------------------------------+
</pre> <h3>Different aggregations and map name suffix variants</h3>
<p>Examples of resulting naming schemes for different aggregations when using the <b>suffix</b> option:</p> <h3>Weekly aggregation</h3>
<pre>t.rast.aggregate input=daily_temp output=weekly_avg_temp \
  basename=weekly_avg_temp method=average granularity=&quot;1 weeks&quot;
t.rast.list weekly_avg_temp
name|mapset|start_time|end_time
weekly_avg_temp_2003_01|climate|2003-01-03 00:00:00|2003-01-10 00:00:00
weekly_avg_temp_2003_02|climate|2003-01-10 00:00:00|2003-01-17 00:00:00
weekly_avg_temp_2003_03|climate|2003-01-17 00:00:00|2003-01-24 00:00:00
weekly_avg_temp_2003_04|climate|2003-01-24 00:00:00|2003-01-31 00:00:00
weekly_avg_temp_2003_05|climate|2003-01-31 00:00:00|2003-02-07 00:00:00
weekly_avg_temp_2003_06|climate|2003-02-07 00:00:00|2003-02-14 00:00:00
weekly_avg_temp_2003_07|climate|2003-02-14 00:00:00|2003-02-21 00:00:00
</pre>
<p>Variant with <b>suffix</b> set to granularity: <br/>
</p>
<pre>t.rast.aggregate input=daily_temp output=weekly_avg_temp \
  basename=weekly_avg_temp suffix=gran method=average \
  granularity=&quot;1 weeks&quot;
t.rast.list weekly_avg_temp
name|mapset|start_time|end_time
weekly_avg_temp_2003_01_03|climate|2003-01-03 00:00:00|2003-01-10 00:00:00
weekly_avg_temp_2003_01_10|climate|2003-01-10 00:00:00|2003-01-17 00:00:00
weekly_avg_temp_2003_01_17|climate|2003-01-17 00:00:00|2003-01-24 00:00:00
weekly_avg_temp_2003_01_24|climate|2003-01-24 00:00:00|2003-01-31 00:00:00
weekly_avg_temp_2003_01_31|climate|2003-01-31 00:00:00|2003-02-07 00:00:00
weekly_avg_temp_2003_02_07|climate|2003-02-07 00:00:00|2003-02-14 00:00:00
weekly_avg_temp_2003_02_14|climate|2003-02-14 00:00:00|2003-02-21 00:00:00
</pre> <h3>Monthly aggregation</h3>
<pre>t.rast.aggregate input=daily_temp output=monthly_avg_temp \
  basename=monthly_avg_temp suffix=gran method=average \
  granularity=&quot;1 months&quot;
t.rast.list monthly_avg_temp
name|mapset|start_time|end_time
monthly_avg_temp_2003_01|climate|2003-01-01 00:00:00|2003-02-01 00:00:00
monthly_avg_temp_2003_02|climate|2003-02-01 00:00:00|2003-03-01 00:00:00
monthly_avg_temp_2003_03|climate|2003-03-01 00:00:00|2003-04-01 00:00:00
monthly_avg_temp_2003_04|climate|2003-04-01 00:00:00|2003-05-01 00:00:00
monthly_avg_temp_2003_05|climate|2003-05-01 00:00:00|2003-06-01 00:00:00
monthly_avg_temp_2003_06|climate|2003-06-01 00:00:00|2003-07-01 00:00:00
</pre> <h3>Yearly aggregation</h3>
<pre>t.rast.aggregate input=daily_temp output=yearly_avg_temp \
  basename=yearly_avg_temp suffix=gran method=average \
  granularity=&quot;1 years&quot;
t.rast.list yearly_avg_temp
name|mapset|start_time|end_time
yearly_avg_temp_2003|climate|2003-01-01 00:00:00|2004-01-01 00:00:00
yearly_avg_temp_2004|climate|2004-01-01 00:00:00|2005-01-01 00:00:00
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.aggregate.ds,</i> <i>t.rast.extract,</i> <i>t.info,</i> <i>r.series,</i> <i>g.region,</i> <i>r.mask</i> <i></i></p>
<p>Temporal data processing Wiki</p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.aggregate source code (history)</p>
<p>Latest change: Tuesday Jan 27 12:40:13 2026 in commit: 5e8b13d47dd4fc81efa5abefe90c34f7a8291fb9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
