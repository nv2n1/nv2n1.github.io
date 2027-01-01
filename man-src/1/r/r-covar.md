---
title: "r.covar(1)"
name: "r-covar"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-covar/"
description: "r.covar – Outputs a covariance/correlation matrix for user-specified raster map layer(s)."
---

<p><i></i><b>r.covar</b> - Outputs a covariance/correlation matrix for user-specified raster map layer(s).</p> <h2>KEYWORDS</h2>
<p>raster, statistics</p> <h2>SYNOPSIS</h2>
<p>r.covar r.covar --help r.covar [-r] map=name[,name,...] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Print correlation matrix</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of raster map(s)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.covar</i> outputs a covariance/correlation matrix for user-specified raster map layer(s). The output can be printed, or saved by redirecting output into a file.</p>
<p>The output is an N x N symmetric covariance (correlation) matrix, where N is the number of raster map layers specified on the command line.</p> <h2>NOTES</h2>
<p>This module can be used as the first step of a principle components transformation. The covariance matrix would be input into a system which determines eigen values and eigen vectors. An NxN covariance matrix would result in N real eigen values and N eigen vectors (each composed of N real numbers).</p>
<p>The module <i>m.eigensystem</i> in GRASS Addons can be installed and used to generate the eigenvalues and vectors.</p> <h2>EXAMPLE</h2>
<p>For example, <br/>
</p>
<pre>g.region raster=layer.1 -p
r.covar -r map=layer.1,layer.2,layer.3
</pre>
<p>would produce a 3x3 matrix (values are example only): <br/>
</p>
<pre>     1.000000  0.914922  0.889581
     0.914922  1.000000  0.939452
     0.889581  0.939452  1.000000
</pre>
<p>In the above example, the eigen values and corresponding eigen vectors for the covariance matrix are: <br/>
</p>
<pre>component   eigen value               eigen vector
    1       1159.745202   &lt;0.691002  0.720528  0.480511&gt;
    2          5.970541   &lt;0.711939 -0.635820 -0.070394&gt;
    3        146.503197   &lt;0.226584  0.347470 -0.846873&gt;
</pre>
<p>The component corresponding to each vector can be produced using <i>r.mapcalc</i> as follows: <br/>
</p>
<pre>r.mapcalc &quot;pc.1 = 0.691002*layer.1 + 0.720528*layer.2 + 0.480511*layer.3&quot;
r.mapcalc &quot;pc.2 = 0.711939*layer.1 - 0.635820*layer.2 - 0.070394*layer.3&quot;
r.mapcalc &quot;pc.3 = 0.226584*layer.1 + 0.347470*layer.2 - 0.846873*layer.3&quot;
</pre>
<p>Note that based on the relative sizes of the eigen values, <i>pc.1</i> will contain about 88% of the variance in the data set, <i>pc.2</i> will contain about 1% of the variance in the data set, and <i>pc.3</i> will contain about 11% of the variance in the data set. Also, note that the range of values produced in <i>pc.1</i>, <i>pc.2</i>, and <i>pc.3</i> will not (in general) be the same as those for <i>layer.1</i>, <i>layer.2</i>, and <i>layer.3</i>. It may be necessary to rescale <i>pc.1</i>, <i>pc.2</i> and <i>pc.3</i> to the desired range (e.g. 0-255). This can be done with <i>r.rescale</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.pca,</i> <i>m.eigensystem (Addon),</i> <i>r.mapcalc,</i> <i>r.rescale</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.covar source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
