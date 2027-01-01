---
title: "r.series(1)"
name: "r-series"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-series/"
description: "r.series – Makes each output cell value a function of the values assigned to the corresponding cells in the input raster map layers."
---

<p><i></i><b>r.series</b> - Makes each output cell value a function of the values assigned to the corresponding cells in the input raster map layers.</p> <h2>KEYWORDS</h2>
<p>raster, aggregation, series, parallel</p> <h2>SYNOPSIS</h2>
<p>r.series r.series --help r.series [-nz] [input=name[,name,...]] [file=name] output=name[,name,...] method=string[,string,...] [quantile=float[,float,...]] [weights=float[,float,...]] [range=lo,hi] [nprocs=integer] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Propagate NULLs</dd> 
<dt><b>-z</b></dt> 
<dd>Do not keep files open</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input file with one raster map name and optional one weight per line, field separator between name and weight is | (pipe)</dd> 
<dt><b>output</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>method</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Aggregate operation <br/> Options: <i>average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, tvalue, quart1, quart3, perc90, quantile, skewness, kurtosis</i></dd> 
<dt><b>quantile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Quantile to calculate for method=quantile <br/> Options: <i>0.0-1.0</i></dd> 
<dt><b>weights</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Weighting factor for each input map, default value is 1.0 for each input map</dd> 
<dt><b>range</b>=<i>lo,hi</i></dt> 
<dd>Ignore values outside this range</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.series</i> makes each output cell value a function of the values assigned to the corresponding cells in the input raster map layers.</p>
<p><i>Figure: Illustration for an average of three input rasters</i></p>
<p>Following methods are available:</p> <ul> <li>average: average value</li> <li>count: count of non-NULL cells</li> <li>median: median value</li> <li>mode: most frequently occurring value</li> <li>minimum: lowest value</li> <li>min_raster: raster map number with the minimum time-series value</li> <li>maximum: highest value</li> <li>max_raster: raster map number with the maximum time-series value</li> <li>stddev: standard deviation</li> <li>range: range of values (max - min)</li> <li>sum: sum of values</li> <li>variance: statistical variance</li> <li>diversity: number of different values</li> <li>slope: linear regression slope</li> <li>offset: linear regression offset</li> <li>detcoeff: linear regression coefficient of determination</li> <li>tvalue: linear regression t-value</li> <li>quart1: first quartile</li> <li>quart3: third quartile</li> <li>perc90: ninetieth percentile</li> <li>quantile: arbitrary quantile</li> <li>skewness: skewness</li> <li>kurtosis: kurtosis</li>
</ul><p>Note that most parameters accept multiple answers, allowing multiple aggregates to be computed in a single run, e.g.:</p>
<pre>r.series input=map1,...,mapN \
         output=map.mean,map.stddev \
	 method=average,stddev
</pre><p>or:</p>
<pre>r.series input=map1,...,mapN \
         output=map.p10,map.p50,map.p90 \
         method=quantile,quantile,quantile \
         quantile=0.1,0.5,0.9
</pre><p>The same number of values must be provided for all options.</p><h2>NOTES</h2> <h3>No-data (NULL) handling</h3>
<p>With <i>-n</i> flag, any cell for which any of the corresponding input cells are NULL is automatically set to NULL (NULL propagation). The aggregate function is not called, so all methods behave this way with respect to the <i>-n</i> flag.</p>
<p>Without <i>-n</i> flag, the complete list of inputs for each cell (including NULLs) is passed to the aggregate function. Individual aggregates can handle data as they choose. Mostly, they just compute the aggregate over the non-NULL values, producing a NULL result only if all inputs are NULL.</p> <h3>Minimum and maximum analysis</h3>
<p>The <i>min_raster</i> and <i>max_raster</i> methods generate a map with the number of the raster map that holds the minimum/maximum value of the time-series. The numbering starts at <i>0</i> up to <i>n</i> for the first and the last raster listed in <i>input=</i>, respectively.</p> <h3>Range analysis</h3>
<p>If the <i>range=</i> option is given, any values which fall outside that range will be treated as if they were NULL. The <i>range</i> parameter can be set to <i>low,high</i> thresholds: values outside of this range are treated as NULL (i.e., they will be ignored by most aggregates, or will cause the result to be NULL if -n is given). The <i>low,high</i> thresholds are floating point, so use <i>-inf</i> or <i>inf</i> for a single threshold (e.g., <i>range=0,inf</i> to ignore negative values, or <i>range=-inf,-200.4</i> to ignore values above -200.4).</p> <h3>Linear regression</h3>
<p>Linear regression (slope, offset, coefficient of determination, t-value) assumes equal time intervals. If the data have irregular time intervals, NULL raster maps can be inserted into time series to make time intervals equal (see example).</p> <h3>Quantiles</h3>
<p><i>r.series</i> can calculate arbitrary quantiles.</p> <h3>Memory consumption</h3>
<p>Memory usage is not an issue, as <i>r.series</i> only needs to hold one row from each map at a time.</p> <h3>Management of open file limits</h3>
<p>The maximum number of raster maps that can be processed is given by the user-specific limit of the operating system. For example, the soft limits for users are typically 1024 files. The soft limit can be changed with e.g. ulimit -n 4096 (UNIX-based operating systems) but it cannot be higher than the hard limit. If the latter is too low, you can as superuser add an entry in: <br/>
</p>
<pre>/etc/security/limits.conf
# &lt;domain&gt;      &lt;type&gt;  &lt;item&gt;         &lt;value&gt;
your_username  hard    nofile          4096
</pre>
<p>This will raise the hard limit to 4096 files. Also have a look at the overall limit of the operating system <br/>
</p>
<pre>cat /proc/sys/fs/file-max
</pre>
<p>which on modern Linux systems is several 100,000 files.</p>
<p>For each map a weighting factor can be specified using the <i>weights</i> option. Using weights can be meaningful when computing the sum or average of maps with different temporal extent. The default weight is 1.0. The number of weights must be identical to the number of input maps and must have the same order. Weights can also be specified in the input file.</p>
<p>Use the <b>-z</b> flag to analyze large amounts of raster maps without hitting open files limit and the <i>file</i> option to avoid hitting the size limit of command line arguments. Note that the computation using the <i>file</i> option is slower than with the <i>input</i> option. For every single row in the output map(s) all input maps are opened and closed. The amount of RAM will rise linearly with the number of specified input maps. The <i>input</i> and <i>file</i> options are mutually exclusive: the former is a comma separated list of raster map names and the latter is a text file with a new line separated list of raster map names and optional weights. As separator between the map name and the weight the character &quot;|&quot; must be used.</p> <h3>Performance</h3>
<p>To enable parallel processing, the user can specify the number of threads to be used with the <b>nprocs</b> parameter (default 1). The <b>memory</b> parameter (default 300 MB) can also be provided to determine the size of the buffer in MB for computation. <br/> <i>Figure: Benchmark on the left shows execution time for different</i> <i>number of cells, benchmark on the right shows execution time</i> <i>for different memory size for 10000x10000 raster. See benchmark scripts in source code.</i> <i>(Intel Core i9-10940X CPU @ 3.30GHz x 28) </i></p>
<p>To reduce the memory requirements to minimum, set option <b>memory</b> to zero. To take advantage of the parallelization, GRASS needs to compiled with OpenMP enabled.</p> <h2>EXAMPLES</h2>
<p>Using <i>r.series</i> with wildcards: <br/>
</p>
<pre>r.series input=&quot;`g.list pattern=’insitu_data.*’ sep=,`&quot; \
         output=insitu_data.stddev method=stddev
</pre>
<p>Note the <i>g.list</i> script also supports regular expressions for selecting map names.</p>
<p>Using <i>r.series</i> with NULL raster maps (in order to consider a &quot;complete&quot; time series): <br/>
</p>
<pre>r.mapcalc &quot;dummy = null()&quot;
r.series in=map2001,map2002,dummy,dummy,map2005,map2006,dummy,map2008 \
         out=res_slope,res_offset,res_coeff meth=slope,offset,detcoeff
</pre>
<p>Example for multiple aggregates to be computed in one run (3 resulting aggregates from two input maps): <br/>
</p>
<pre>r.series in=one,two out=result_avg,res_slope,result_count meth=sum,slope,count
</pre>
<p>Example to use the file option of r.series: <br/>
</p>
<pre>cat &gt; input.txt &lt;&lt; EOF
map1
map2
map3
EOF
r.series file=input.txt out=result_sum meth=sum
</pre>
<p>Example to use the file option of r.series including weights. The weight 0.75 should be assigned to map2. As the other maps do not have weights we can leave it out: <br/>
</p>
<pre>cat &gt; input.txt &lt;&lt; EOF
map1
map2|0.75
map3
EOF
r.series file=input.txt out=result_sum meth=sum
</pre>
<p>Example for counting the number of days above a certain temperature using daily average maps (’???’ as DOY wildcard): <br/>
</p>
<pre># Approach for shell based systems
r.series input=`g.list rast pattern=&quot;temp_2003_???_avg&quot; separator=comma` \
         output=temp_2003_days_over_25deg range=25.0,100.0 method=count
# Approach in two steps (e.g., for Windows systems)
g.list rast pattern=&quot;temp_2003_???_avg&quot; output=mapnames.txt
r.series file=mapnames.txt \
         output=temp_2003_days_over_25deg range=25.0,100.0 method=count
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.list,</i> <i>g.region,</i> <i>r.quantile,</i> <i>r.series.accumulate,</i> <i>r.series.interp,</i> <i>r.univar</i> <i></i></p>
<p>Hints for large raster data processing</p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.series source code (history)</p>
<p>Latest change: Monday Jul 21 09:23:56 2025 in commit: e8b8e9f0d6f1630218faaa18f26b115d93fa371b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
