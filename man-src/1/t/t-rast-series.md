---
title: "t.rast.series(1)"
name: "t-rast-series"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-series/"
description: "t.rast.series – Performs different aggregation algorithms from r.series on all or a subset of raster maps in a space time raster dataset."
---

<p><i></i><b>t.rast.series</b> - Performs different aggregation algorithms from r.series on all or a subset of raster maps in a space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, aggregation, series, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.series t.rast.series --help t.rast.series [-tn] input=name method=string[,string,...] [quantile=float[,float,...]] [order=string[,string,...]] [nprocs=integer] [memory=memory in MB] [where=sql_query] output=name[,name,...] [file_limit=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Do not assign the space time raster dataset start and end time to the output map</dd> 
<dt><b>-n</b></dt> 
<dd>Propagate NULLs</dd> 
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
<dt><b>method</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Aggregate operation to be performed on the raster maps <br/> Options: <i>average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, quart1, quart3, perc90, quantile, skewness, kurtosis</i> <br/> Default: <i>average</i></dd> 
<dt><b>quantile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Quantile to calculate for method=quantile <br/> Options: <i>0.0-1.0</i></dd> 
<dt><b>order</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Sort the maps by category <br/> Options: <i>id, name, creator, mapset, creation_time, modification_time, start_time, end_time, north, south, west, east, min, max</i> <br/> Default: <i>start_time</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>output</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name for output raster map(s)</dd> 
<dt><b>file_limit</b>=<i>integer</i></dt> 
<dd>The maximum number of open files allowed for each r.series process <br/> Default: <i>1000</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The input of this module is a single space time raster dataset, the output is a single raster map layer. A subset of the input space time raster dataset can be selected using the <b>where</b> option. The sorting of the raster map layer can be set using the <b>order</b> option. Be aware that the order of the maps can significantly influence the result of the aggregation (e.g.: slope). By default the maps are ordered by <b>start_time</b>.</p>
<p><i>t.rast.series</i> is a simple wrapper for the raster module <b>r.series</b>. It supports a subset of the aggregation methods of <b>r.series</b>.</p> <h2>NOTES</h2>
<p>To avoid problems with too many open files, by default, the maximum number of open files is set to 1000. If the number of input raster files exceeds this number, the <b>-z</b> flag will be invoked. Because this will slow down processing, the user can set a higher limit with the <b>file_limit</b> parameter. Note that <b>file_limit</b> limit should not exceed the user-specific limit on open files set by your operating system. See the Wiki for more information.</p> <h2>Performance</h2>
<p>To enable parallel processing, the user can specify the number of threads to be used with the <b>nprocs</b> parameter (default 1). The <b>memory</b> parameter (default 300 MB) can also be provided to determine the size of the buffer in MB for computation. Both parameters are passed to r.series. To take advantage of the parallelization, GRASS needs to be compiled with OpenMP enabled.</p> <h2>EXAMPLES</h2> <h3>Estimate the average temperature for the whole time series</h3>
<p>Here the entire stack of input maps is considered: <br/>
</p>
<pre>t.rast.series input=tempmean_monthly output=tempmean_average method=average
</pre> <h3>Estimate the average temperature for a subset of the time series</h3>
<p>Here the stack of input maps is limited to a certain period of time: <br/>
</p>
<pre>t.rast.series input=tempmean_daily output=tempmean_season method=average \
  where=&quot;start_time &gt;= ’2012-06’ and start_time &lt;= ’2012-08’&quot;
</pre> <h3>Climatology: single month in a multi-annual time series</h3>
<p>By considering only a single month in a multi-annual time series the so-called climatology can be computed. Estimate average temperature for all January maps in the time series: <br/>
</p>
<pre>t.rast.series input=tempmean_monthly \
    method=average output=tempmean_january \
    where=&quot;strftime(’%m’, start_time)=’01’&quot;
# equivalently, we can use
t.rast.series input=tempmean_monthly \
    output=tempmean_january method=average \
    where=&quot;start_time = datetime(start_time, ’start of year’, ’0 month’)&quot;
# if we want also February and March averages
t.rast.series input=tempmean_monthly \
    output=tempmean_february method=average \
    where=&quot;start_time = datetime(start_time, ’start of year’, ’1 month’)&quot;
t.rast.series input=tempmean_monthly \
    output=tempmean_march method=average \
    where=&quot;start_time = datetime(start_time, ’start of year’, ’2 month’)&quot;
</pre>
<p>Generalizing a bit, we can estimate monthly climatologies for all months by means of different methods <br/>
</p>
<pre>for i in `seq -w 1 12` ; do
  for m in average stddev minimum maximum ; do
    t.rast.series input=tempmean_monthly method=${m} output=tempmean_${m}_${i} \
    where=&quot;strftime(’%m’, start_time)=’${i}’&quot;
  done
done
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.series,</i> <i>t.create,</i> <i>t.info</i> <i></i></p>
<p>Temporal data processing Wiki</p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.series source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
