---
title: "r.stats.quantile(1)"
name: "r-stats-quantile"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-stats-quantile/"
description: "r.stats.quantile – Compute category quantiles using two passes."
---

<p><i></i><b>r.stats.quantile</b> - Compute category quantiles using two passes.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, zonal statistics, percentile, quantile</p> <h2>SYNOPSIS</h2>
<p>r.stats.quantile r.stats.quantile --help r.stats.quantile [-rpt] base=name cover=name [quantiles=integer] [percentiles=float[,float,...]] [bins=integer] [output=name[,name,...]] [file=name] [separator=character] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Create reclass map with statistics as category labels</dd> 
<dt><b>-p</b></dt> 
<dd>Do not create output maps; just print statistics</dd> 
<dt><b>-t</b></dt> 
<dd>Print statistics in table format [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=csv instead.</dd> 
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
<dt><b>quantiles</b>=<i>integer</i></dt> 
<dd>Number of quantiles</dd> 
<dt><b>percentiles</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>List of percentiles <br/> Default: <i>50</i></dd> 
<dt><b>bins</b>=<i>integer</i></dt> 
<dd>Number of bins to use <br/> Default: <i>1000</i></dd> 
<dt><b>output</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Resultant raster map(s)</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.stats.quantile</i> is a tool to analyse exploratory statistics of a floating-point &quot;cover layer&quot; according to how it intersects with objects in a &quot;base layer&quot;. It provides quantile calculations as selected &quot;zonal statistics&quot;.</p> <h2>NOTES</h2>
<p><i>r.stats.quantile</i> is intended to be a partial replacement for <i>r.statistics</i>, with support for floating-point cover maps. It provides quantile calculations, which are absent from <i>r.stats.zonal</i>.</p>
<p>Quantiles are calculated following algorithm 7 from Hyndman and Fan (1996), which is also the default in R and numpy.</p> <h2>EXAMPLE</h2>
<p>In this example, the raster polygon map zipcodes in the North Carolina sample dataset is used to calculate quantile raster statistics using the elevation raster map: <br/>
</p>
<pre>g.region raster=zipcodes -p
# print quantiles
r.stats.quantile base=zipcodes cover=elevation quantiles=3 -p
27511:0:33.333333:134.717392
27511:1:66.666667:143.985723
27513:0:33.333333:140.669993
27513:1:66.666667:146.279449
27518:0:33.333333:115.140101
27518:1:66.666667:129.893723
[...]
# write out percentile raster maps
r.stats.quantile base=zipcodes cover=elevation percentiles=25,50,75 \
  output=zipcodes_elev_q25,zipcodes_elev_q50,zipcodes_elev_q75
</pre> <h2>REFERENCES</h2> <ul> <li>Hyndman and Fan (1996) <i>Sample Quantiles in Statistical</i> <i>Packages</i>, <b>American Statistician</b>. American Statistical Association. 50 (4): 361-365. DOI: 10.2307/2684934</li> <li><i>Engineering</i> <i>Statistics Handbook: Percentile</i>, NIST</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.quantile,</i> <i>r.stats.zonal,</i> <i>r.statistics</i> <i></i></p> <h2>AUTHORS</h2>
<p>Glynn Clements <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.stats.quantile source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
