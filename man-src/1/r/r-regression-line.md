---
title: "r.regression.line(1)"
name: "r-regression-line"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-regression-line/"
description: "r.regression.line – Calculates linear regression from two raster maps: y = a + b*x."
---

<p><i></i><b>r.regression.line</b> - Calculates linear regression from two raster maps: y = a + b*x.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, regression</p> <h2>SYNOPSIS</h2>
<p>r.regression.line r.regression.line --help r.regression.line [-g] mapx=name mapy=name [output=name] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Print in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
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
<dt><b>mapx</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Map for x coefficient</dd> 
<dt><b>mapy</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Map for y coefficient</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>ASCII file for storing regression coefficients (output to screen if file not specified).</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.regression.line</i> calculates a linear regression from two raster maps, according to the formula <br/>
</p>
<pre>y = a + b*x
</pre>
<p>where <br/>
</p>
<pre>x
y
</pre>
<p>represent the input raster maps.</p>
<p>Optionally, it saves regression coefficients as a ASCII file. The result includes the following coefficients: offset/intercept (a) and gain/slope (b), correlation coefficient (R), number of elements (N), means (medX, medY), standard deviations (sdX, sdY), and the F test for testing the significance of the regression model as a whole (F).</p> <h2>NOTES</h2>
<p>The results for offset/intercept (a) and gain/slope (b) are identical to that obtained from R-stats’s lm() function.</p> <h2>EXAMPLE</h2>
<p>Comparison of two DEMs (SRTM and NED, both at 30m resolution), provided in the North Carolina sample dataset: <br/>
</p>
<pre>g.region raster=elev_srtm_30m -p
r.regression.line mapx=elev_ned_30m mapy=elev_srtm_30m
 y = a + b*x
   a (Offset): -1.659279
   b (Gain): 1.043968
   R (sumXY - sumX*sumY/N): 0.894038
   N (Number of elements): 225000
   F (F-test significance): 896093.366283
   meanX (Mean of map1): 110.307571
   sdX (Standard deviation of map1): 20.311998
   meanY (Mean of map2): 113.498292
   sdY (Standard deviation of map2): 23.718307
</pre>
<p>Using the script style flag AND <i>eval</i> to make results available in the shell: <br/>
</p>
<pre>g.region raster=elev_srtm_30m -p
eval `r.regression.line -g mapx=elev_ned_30m mapy=elev_srtm_30m`
# print result stored in respective variables
echo $a
-1.659279
echo $b
1.043968
echo $R
0.894038
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.correlate,</i> <i>r.regression.multi,</i> <i>r.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>Dr. Agustin Lobo - alobo at ija.csic.es <br/> Updated to GRASS 5.7 Michael Barton, Arizona State University <br/> Script style output Markus Neteler <br/> Conversion to C module Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.regression.line source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
