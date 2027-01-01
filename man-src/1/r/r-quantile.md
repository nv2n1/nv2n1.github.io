---
title: "r.quantile(1)"
name: "r-quantile"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-quantile/"
description: "r.quantile – Compute quantiles using two passes."
---

<p><i></i><b>r.quantile</b> - Compute quantiles using two passes.</p> <h2>KEYWORDS</h2>
<p>raster, algebra, statistics, percentile, quantile</p> <h2>SYNOPSIS</h2>
<p>r.quantile r.quantile --help r.quantile [-r] input=name [quantiles=integer] [percentiles=float[,float,...]] [bins=integer] [file=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Generate recode rules based on quantile-defined intervals</dd> 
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
<dt><b>quantiles</b>=<i>integer</i></dt> 
<dd>Number of quantiles <br/> Default: <i>4</i></dd> 
<dt><b>percentiles</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>List of percentiles</dd> 
<dt><b>bins</b>=<i>integer</i></dt> 
<dd>Number of bins to use <br/> Default: <i>1000000</i></dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.quantile</i> computes quantiles in a manner suitable for use with large amounts of data. It is using two passes.</p> <h2>NOTES</h2>
<p>Quantiles are calculated following algorithm 7 from Hyndman and Fan (1996), which is also the default in R and numpy.</p> <h2>EXAMPLE</h2>
<p>Calculation of elevation quantiles (printed to standard-out): <br/>
</p>
<pre>g.region raster=elevation -p
r.quantile input=elevation percentiles=0.1,1,10,25,50,75,90,99,99.9
</pre>
<p>The output of <i>r.quantile</i> can be used for quantile classification: <br/>
</p>
<pre>g.region raster=elevation -p
r.quantile elevation quantiles=5 -r --quiet | r.recode elevation \
           out=elev_quant5 rules=-
</pre> <h2>REFERENCES</h2> <ul> <li>Hyndman and Fan (1996) <i>Sample Quantiles in Statistical</i> <i>Packages</i>, <b>American Statistician</b>. American Statistical Association. 50 (4): 361-365. DOI: 10.2307/2684934</li> <li><i>Engineering</i> <i>Statistics Handbook: Percentile</i>, NIST</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mode,</i> <i>r.quant,</i> <i>r.recode,</i> <i>r.series,</i> <i>r.stats,</i> <i>r.stats.quantile,</i> <i>r.stats.zonal,</i> <i>r.statistics,</i> <i>r.univar,</i> <i>v.rast.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>Glynn Clements <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.quantile source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
