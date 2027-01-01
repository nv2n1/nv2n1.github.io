---
title: "v.normal(1)"
name: "v-normal"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-normal/"
description: "v.normal – Tests for normality for vector points."
---

<p><i></i><b>v.normal</b> - Tests for normality for vector points.</p> <h2>KEYWORDS</h2>
<p>vector, statistics, points, point pattern</p> <h2>SYNOPSIS</h2>
<p>v.normal v.normal --help v.normal [-rl] map=name [layer=string] tests=range[,range,...] column=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Use only points in current region</dd> 
<dt><b>-l</b></dt> 
<dd>Lognormality instead of normality</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>tests</b>=<i>range[,</i><i>range</i>,...] <b>[required]</b></dt> 
<dd>Lists of tests (1-15) <br/> E.g. 1,3-8,13</dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.normal</i> computes tests of normality on vector points.</p> <h2>NOTES</h2>
<p>The tests that <i>v.normal</i> performs are indexed below. The tests that are performed are specified by giving an index, ranges of indices, or multiple thereof.</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Sample skewness and kurtosis</dd> 
<dt><b>2</b></dt> 
<dd>Geary’s a-statistic and an approximate normal transformation</dd> 
<dt><b>3</b></dt> 
<dd>Extreme normal deviates</dd> 
<dt><b>4</b></dt> 
<dd>D’Agostino’s D-statistic</dd> 
<dt><b>5</b></dt> 
<dd>Modified Kuiper V-statistic</dd> 
<dt><b>6</b></dt> 
<dd>Modified Watson U^2-statistic</dd> 
<dt><b>7</b></dt> 
<dd>Durbin’s Exact Test (modified Kolmogorov)</dd> 
<dt><b>8</b></dt> 
<dd>Modified Anderson-Darling statistic</dd> 
<dt><b>9</b></dt> 
<dd>Modified Cramer-Von Mises W^2-statistic</dd> 
<dt><b>10</b></dt> 
<dd>Kolmogorov-Smirnov D-statistic (modified for normality testing)</dd> 
<dt><b>11</b></dt> 
<dd>Chi-Square test statistic (equal probability classes) and the number of degrees of freedom</dd> 
<dt><b>12</b></dt> 
<dd>Shapiro-Wilk W Test</dd> 
<dt><b>13</b></dt> 
<dd>Weisberg-Binghams W’’ (similar to Shapiro-Francia’s W’)</dd> 
<dt><b>14</b></dt> 
<dd>Royston’s extension of W for large samples</dd> 
<dt><b>15</b></dt> 
<dd>Kotz Separate-Families Test for Lognormality vs. Normality</dd>
</dl> <h2>EXAMPLE</h2>
<p>Compute the sample skewness and kurtosis, Geary’s a-statistic and an approximate normal transformation, extreme normal deviates, and Royston’s W for the <i>random</i> vector points: <br/>
</p>
<pre>g.region raster=elevation -p
v.random random n=200
v.db.addtable random column=&quot;elev double precision&quot;
v.what.rast random rast=elevation column=elev
v.normal random tests=1-3,14 column=elev
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.univar</i> <i></i></p> <h2>AUTHORS</h2>
<p>James Darrell McCauley &lt;darrell@mccauley-usa.com&gt;, <br/> when he was at: Agricultural Engineering Purdue University</p> <h2>SOURCE CODE</h2>
<p>Available at: v.normal source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
