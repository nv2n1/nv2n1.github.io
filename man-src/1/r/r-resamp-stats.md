---
title: "r.resamp.stats(1)"
name: "r-resamp-stats"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-resamp-stats/"
description: "r.resamp.stats – Resamples raster map layers to a coarser grid using aggregation."
---

<p><i></i><b>r.resamp.stats</b> - Resamples raster map layers to a coarser grid using aggregation.</p> <h2>KEYWORDS</h2>
<p>raster, resample, univariate statistics, aggregation</p> <h2>SYNOPSIS</h2>
<p>r.resamp.stats r.resamp.stats --help r.resamp.stats [-nw] input=name output=name [method=string] [quantile=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Propagate NULLs</dd> 
<dt><b>-w</b></dt> 
<dd>Weight according to area (slower)</dd> 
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
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Aggregation method <br/> Options: <i>average, median, mode, minimum, maximum, range, quart1, quart3, perc90, sum, variance, stddev, quantile, count, diversity</i> <br/> Default: <i>average</i></dd> 
<dt><b>quantile</b>=<i>float</i></dt> 
<dd>Quantile to calculate for method=quantile <br/> Options: <i>0.0-1.0</i> <br/> Default: <i>0.5</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.resamp.stats</i> fills a grid cell (raster) matrix with aggregated values generated from a set of input layer data points.</p>
<p>Without the <i>-w</i> switch, the aggregate is computed over all of the input cells whose centers lie within the output cell.</p>
<p>With the <i>-w</i> switch, the aggregate uses the values from all input cells which intersect the output cell, weighted according to the proportion of the source cell which lies inside the output cell. This is slower, but produces a more accurate result.</p> <h2>NOTES</h2>
<p>Resampling modules (<i>r.resample, r.resamp.stats, r.resamp.interp,</i> <i>r.resamp.rst</i>) resample the map to match the current region settings.</p>
<p>The notion of weighting doesn’t make any sense for the min and max aggregates. However, the <i>-w</i> flag still has significance in that, when multiple destination cells overlap a source cell, the source cell is included in the calculation of all of the destination cells.</p> <h2>EXAMPLE</h2>
<p>Resample elevation raster map to a lower resolution (from 6m to 20m; North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=el_D782_6m -p
g.region res=20 -ap
# from 6m to 20m: weighted resampling -w
r.resamp.stats -w input=el_D782_6m output=el_D782_20m
</pre><p><i>Resampling of 6m DEM (left) to 20m DEM (right) with weighted resampling (subset)</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.resample,</i> <i>r.resamp.rst,</i> <i>r.resamp.filter,</i> <i>r.resamp.interp,</i> <i>r.neighbors</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p>
<p>Examples how statistical functions are applied can be found in the r.neighbors module documentation.</p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.resamp.stats source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
