---
title: "r.series.accumulate(1)"
name: "r-series-accumulate"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-series-accumulate/"
description: "r.series.accumulate – Makes each output cell value a accumulationfunction of the values assigned to the corresponding cells in the input raster map layers."
---

<p><i></i><b>r.series.accumulate</b> - Makes each output cell value a accumulationfunction of the values assigned to the corresponding cells in the input raster map layers.</p> <h2>KEYWORDS</h2>
<p>raster, series, accumulation</p> <h2>SYNOPSIS</h2>
<p>r.series.accumulate r.series.accumulate --help r.series.accumulate [-nzf] [basemap=name] [input=name[,name,...]] [file=name] output=name [scale=float] [shift=float] [lower=name] [upper=name] [range=min,max] [limits=lower,upper] [method=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Propagate NULLs</dd> 
<dt><b>-z</b></dt> 
<dd>Do not keep files open</dd> 
<dt><b>-f</b></dt> 
<dd>Create a FCELL map (floating point single precision) as output</dd> 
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
<dt><b>basemap</b>=<i>name</i></dt> 
<dd>Existing map to be added to output</dd> 
<dt><b>input</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input file with raster map names, one per line</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale factor for input <br/> Default: <i>1.0</i></dd> 
<dt><b>shift</b>=<i>float</i></dt> 
<dd>Shift factor for input <br/> Default: <i>0.0</i></dd> 
<dt><b>lower</b>=<i>name</i></dt> 
<dd>The raster map specifying the lower accumulation limit, also called baseline</dd> 
<dt><b>upper</b>=<i>name</i></dt> 
<dd>The raster map specifying the upper accumulation limit, also called cutoff. Only applied to BEDD computation.</dd> 
<dt><b>range</b>=<i>min,max</i></dt> 
<dd>Ignore values outside this range</dd> 
<dt><b>limits</b>=<i>lower,upper</i></dt> 
<dd>Use these limits in case lower and/or upper input maps are not defined <br/> Default: <i>10,30</i></dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>This method will be applied to compute the accumulative values from the input maps <br/> Options: <i>gdd, bedd, huglin, mean</i> <br/> Default: <i>gdd</i> <br/> <b>gdd</b>: Growing Degree Days or Winkler indices <br/> <b>bedd</b>: Biologically Effective Degree Days <br/> <b>huglin</b>: Huglin Heliothermal index <br/> <b>mean</b>: Mean: sum(input maps)/(number of input maps)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.series.accumulate</i> calculates (accumulated) raster value using growing degree days (GDDs)/Winkler indices’s, Biologically Effective Degree Days (BEDD), Huglin heliothermal indices or an average approach from several input maps for a given day. Accumulation of e.g. degree-days to growing degree days (GDDs) can be done by providing a <i>basemap</i> with GDDs of the previous day.</p>
<p>The flag <b>-a</b> determines the average computation of the input raster maps. In case the flag is not set, the average calculation is: <br/>
</p>
<pre>    average = (min + max) / 2
</pre><p>In case the flag was set, the calculation changes to arithmetic mean
</p><pre>    average = sum(input maps) / (number of input maps)
</pre>
<p><b>GDD</b> Growing Degree Days are calculated as <br/>
</p>
<pre>    gdd = average - lower
</pre>
<p>In case the <b>-a</b> is set, the Winkler indices are calculated instead of GDD, usually accumulated for the period April 1st to October 31st (northern hemisphere) or the period October 1st to April 30th (southern hemisphere).</p>
<p><b>BEDDs</b> Biologically Effective Degree Days are calculated as <br/>
</p>
<pre>    bedd = average - lower
</pre><p>with an optional upper <i>cutoff</i> applied to the average instead of the temperature values.</p><p>The <b>Huglin heliothermal index</b> is calculated as <br/>
</p>
<pre>    huglin = (average + max) / 2 - lower
</pre><p>usually accumulated for the period April 1st to September 30th (northern hemisphere) or the period September 1st to April 30th (southern hemisphere).</p><p><b>Mean</b> raster values are calculated as <br/>
</p>
<pre>    mean = average
</pre>
<p>For all the formulas <i>min</i> is the minimum value, <i>max</i> the maximum value and <i>average</i> the average value. The <i>min</i>, <i>max</i> and <i>average</i> values are automatically calculated from the input maps.</p>
<p>The <i>shift</i> and <i>scale</i> values are applied directly to the input values. The <i>lower</i> and <i>upper</i> maps, as well as the <i>range</i> options are applied to constrain the accumulation. In case the <i>lower</i> and <i>upper</i> maps are not provided the <i>limits</i> option with default values will be applied.</p>
<p>If an existing map is provided with the <i>basemap</i> option, the values of this map are added to the output.</p> <h2>NOTES</h2>
<p>The <i>scale</i> and <i>shift</i> parameters are used to transform input values with <br/>
</p>
<pre>    new = old * scale + shift
</pre>
<p>With the <i>-n</i> flag, any cell for which any of the corresponding input cells are NULL is automatically set to NULL (NULL propagation) and the accumulated value is not calculated.</p>
<p>Negative results are set to 0 (zero).</p>
<p>Without the <i>-n</i> flag, all non-NULL cells are used for calculation.</p>
<p>If the <i>range=</i> option is given, any values which fall outside that range will be treated as if they were NULL. Note that the range is applied to the scaled and shifted input data. The <i>range</i> parameter can be set to <i>low,high</i> thresholds: values outside of this range are treated as NULL (i.e., they will be ignored by most aggregates, or will cause the result to be NULL if -n is given). The <i>low,high</i> thresholds are floating point, so use <i>-inf</i> or <i>inf</i> for a single threshold (e.g., <i>range=0,inf</i> to ignore negative values, or <i>range=-inf,-200.4</i> to ignore values above -200.4).</p>
<p>The maximum number of raster maps that can be processed is given by the user-specific limit of the operating system. For example, the soft limits for users are typically 1024 files. The soft limit can be changed with e.g. ulimit -n 4096 (UNIX-based operating systems) but it cannot be higher than the hard limit. If the latter is too low, you can as superuser add an entry in: <br/>
</p>
<pre>/etc/security/limits.conf
# &lt;domain&gt;      &lt;type&gt;  &lt;item&gt;         &lt;value&gt;
your_username  hard    nofile          4096
</pre><p>This will raise the hard limit to 4096 files. Also have a look at the overall limit of the operating system
</p><pre>cat /proc/sys/fs/file-max
</pre><p>which on modern Linux systems is several 100,000 files.</p><p>Use the <b>-z</b> flag to analyze large amounts of raster maps without hitting open files limit and the <i>file</i> option to avoid hitting the size limit of command line arguments. Note that the computation using the <i>file</i> option is slower than with the <i>input</i> option. For every single row in the output map(s) all input maps are opened and closed. The amount of RAM will rise linearly with the number of specified input maps. The <i>input</i> and <i>file</i> options are mutually exclusive: the former is a comma separated list of raster map names and the latter is a text file with a new line separated list of raster map names.</p> <h2>EXAMPLES</h2>
<p>Example with MODIS Land Surface Temperature, transforming values from Kelvin * 50 to degrees Celsius: <br/>
</p>
<pre>r.series.accumulate in=MOD11A1.Day,MOD11A1.Night,MYD11A1.Day,MYD11A1.Night out=MCD11A1.GDD \
      scale=0.02 shift=-273.15 limits=10,30
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.list,</i> <i>g.region,</i> <i>r.series,</i> <i>r.series.interp</i> <i></i></p>
<p>Hints for large raster data processing</p> <h2>REFERENCES</h2> <dl> 
<dt>•</dt> 
<dd>Jones, G.V., Duff, A.A., Hall, A., Myers, J.W., 2010. Spatial analysis of climate in winegrape growing regions in the Western United States. Am. J. Enol. Vitic. 61, 313-326.</dd>
</dl> <h2>AUTHORS</h2>
<p>Markus Metz and Soeren Gebbert (based on r.series)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.series.accumulate source code (history)</p>
<p>Latest change: Thursday Feb 20 11:18:37 2025 in commit: de7a97a89a7da17c9720255612af482b3f42034a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
