---
title: "r.stats.zonal(1)"
name: "r-stats-zonal"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-stats-zonal/"
description: "r.stats.zonal – Calculates category or object oriented statistics (accumulator-based statistics)."
---

<p><i></i><b>r.stats.zonal</b> - Calculates category or object oriented statistics (accumulator-based statistics).</p> <h2>KEYWORDS</h2>
<p>raster, statistics, zonal statistics</p> <h2>SYNOPSIS</h2>
<p>r.stats.zonal r.stats.zonal --help r.stats.zonal [-cr] base=name cover=name method=string output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Cover values extracted from the category labels of the cover map</dd> 
<dt><b>-r</b></dt> 
<dd>Create reclass map with statistics as category labels</dd> 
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
<dd>Method of object-based statistic <br/> Options: <i>count, sum, min, max, range, average, avedev, variance, stddev, skewness, kurtosis, variance2, stddev2, skewness2, kurtosis2</i> <br/> <b>count</b>: Count of values in specified objects <br/> <b>sum</b>: Sum of values in specified objects <br/> <b>min</b>: Minimum of values in specified objects <br/> <b>max</b>: Maximum of values in specified objects <br/> <b>range</b>: Range of values (max - min) in specified objects <br/> <b>average</b>: Average of values in specified objects <br/> <b>avedev</b>: Average deviation of values in specified objects <br/> <b>variance</b>: Variance of values in specified objects <br/> <b>stddev</b>: Standard deviation of values in specified objects <br/> <b>skewness</b>: Skewness of values in specified objects <br/> <b>kurtosis</b>: Kurtosis of values in specified objects <br/> <b>variance2</b>: (2-pass) Variance of values in specified objects <br/> <b>stddev2</b>: (2-pass) Standard deviation of values in specified objects <br/> <b>skewness2</b>: (2-pass) Skewness of values in specified objects <br/> <b>kurtosis2</b>: (2-pass) Kurtosis of values in specified objects</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Resultant raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.stats.zonal</i> is a tool to analyse exploratory statistics of a floating-point &quot;cover layer&quot; according to how it intersects with objects in a &quot;base layer&quot;. A variety of standard statistical measures are possible. This type of analysis is often called <i>zonal statistics</i>. The zones are specified as the <b>base</b> raster map and the statistics are computed from cells in the <b>cover</b> raster map. Notably, the output of this module is spatial: The resulting values are recorded as cell values in the <b>output</b> raster map.</p> <h2>NOTES</h2>
<p><i>r.stats.zonal</i> is intended to be a partial replacement for <i>r.statistics</i>, with support for floating-point cover maps at the expense of not supporting quantiles. For this, see <i>r.stats.quantile</i>.</p> <h2>EXAMPLE</h2>
<p>In this example, the raster polygon map zipcodes in the North Carolina sample dataset is used to calculate zonal raster statistics using the elevation raster map: <br/>
</p>
<pre>g.region raster=zipcodes -p
# pixel count in zipcode areas
r.stats.zonal base=zipcodes cover=elevation method=count output=zipcodes_elev_count
r.colors zipcodes_elev_count color=gyr -g
# average elevation in zipcode areas
r.stats.zonal base=zipcodes cover=elevation method=average output=zipcodes_elev_avg
r.colors zipcodes_elev_avg color=elevation -g
</pre>
<p><i>Figure: ZIP code map on the left shows ZIP code areas,</i> <i>elevation map the respective values per pixel,</i> <i>zonal statistics map on the right shows the average elevation per zone</i> <i>(all maps: spatial subset).</i></p> <h2>SEE ALSO</h2> <ul> <li><i>r.stats.quantile</i> for computing quantiles in zones (objects in base raster map),</li> <li><i>r.quantile</i> for computing quantiles of a whole raster map,</li> <li><i>r.statistics</i> for categorical (integer) zonal statistics,</li> <li><i>r.univar</i> for zonal statistics with textual (non-spatial) output,</li> <li><i>v.vect.stats</i> for statistics of vector points in vector areas.</li>
</ul> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.stats.zonal source code (history)</p>
<p>Latest change: Wednesday May 21 09:11:03 2025 in commit: 45102055f4f205276ad5f85b5775b70c6583a26f</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
