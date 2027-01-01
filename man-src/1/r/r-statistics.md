---
title: "r.statistics(1)"
name: "r-statistics"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-statistics/"
description: "r.statistics – Calculates category or object oriented statistics."
---

<p><i></i><b>r.statistics</b> - Calculates category or object oriented statistics.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, zonal statistics</p> <h2>SYNOPSIS</h2>
<p>r.statistics r.statistics --help r.statistics [-c] base=name cover=name method=string output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Cover values extracted from the category labels of the cover map</dd> 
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
<dt><b>base</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of base raster map</dd> 
<dt><b>cover</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of cover raster map</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Method of object-based statistic <br/> Options: <i>diversity, average, mode, median, avedev, stddev, variance, skewness, kurtosis, min, max, sum</i> <br/> <b>diversity</b>: Diversity of values in specified objects in %% <br/> <b>average</b>: Average of values in specified objects <br/> <b>mode</b>: Mode of values in specified objects <br/> <b>median</b>: Median of values in specified objects <br/> <b>avedev</b>: Average deviation of values in specified objects <br/> <b>stddev</b>: Standard deviation of values in specified objects <br/> <b>variance</b>: Variance of values in specified objects <br/> <b>skewness</b>: Skewnes of values in specified objects <br/> <b>kurtosis</b>: Kurtosis of values in specified objects <br/> <b>min</b>: Minimum of values in specified objects <br/> <b>max</b>: Maximum of values in specified objects <br/> <b>sum</b>: Sum of values in specified objects</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Resultant raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.statistics</i> is a tool to analyse exploratory statistics of a categorical &quot;cover layer&quot; according to how it intersects with objects in a &quot;base layer&quot;. A variety of standard statistical measures are possible (called &quot;zonal statistics&quot; in some GIS). All cells in the base layer are considered one object for the analysis. For some applications, one will first want to prepare the input data so that all areas of contiguous cell category values in the base layer are uniquely identified, which can be done with <i>r.clump</i>. <br/> The available methods are the following:</p> <ul> <li>average deviation</li> <li>average</li> <li>diversity</li> <li>kurtosis</li> <li>maximum</li> <li>median</li> <li>minimum</li> <li>mode</li> <li>skewness</li> <li>standard deviation</li> <li>sum</li> <li>variance</li>
</ul><p>The calculations will be performed on each area of data of the cover layers which fall within each unique value, or category, of the base layer.</p><p>Setting the <i>-c</i> flag the category labels of the covering raster layer will be used. This is nice to avoid the GRASS limitation to integer in raster maps because using category values floating point numbers can be stored.</p>
<p>All calculations create an output layer. The output layer is a reclassified version of the base layer with identical category values, but modified category labels - the results of the calculations are stored in the category labels of the output layer.</p> <h2>NOTES</h2>
<p>For floating-point cover map support, see the alternative <i>r.stats.zonal</i>. For quantile calculations with support for floating-point cover maps, see the alternative <i>r.stats.quantile</i>.</p> <h2>EXAMPLES</h2>
<p>Calculation of average elevation of each field in the Spearfish region: <br/>
</p>
<pre>r.statistics base=fields cover=elevation.dem out=elevstats method=average
r.category elevstats
r.mapcalc &quot;fieldelev = @elevstats&quot;
r.univar fieldelev
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.category,</i> <i>r.clump,</i> <i>r.mode,</i> <i>r.mapcalc,</i> <i>r.neighbors,</i> <i>r.stats.quantile,</i> <i>r.stats.zonal,</i> <i>r.univar</i> <i></i></p> <h2>AUTHOR</h2>
<p>Martin Schroeder, Geographisches Institut Heidelberg, Germany</p> <h2>SOURCE CODE</h2>
<p>Available at: r.statistics source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
