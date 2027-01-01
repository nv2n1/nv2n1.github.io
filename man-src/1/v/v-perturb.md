---
title: "v.perturb(1)"
name: "v-perturb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-perturb/"
description: "v.perturb – Random location perturbations of vector points."
---

<p><i></i><b>v.perturb</b> - Random location perturbations of vector points.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, statistics, random, point pattern, level1</p> <h2>SYNOPSIS</h2>
<p>v.perturb v.perturb --help v.perturb [-sb] input=name [layer=string] output=name [distribution=string] parameters=float[,float,...] [minimum=float] [seed=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Generate random seed (result is non-deterministic)</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>distribution</b>=<i>string</i></dt> 
<dd>Distribution of perturbation <br/> Options: <i>uniform, normal</i> <br/> Default: <i>uniform</i></dd> 
<dt><b>parameters</b>=<i>float[,</i><i>float</i>,...] <b>[required]</b></dt> 
<dd>Parameter(s) of distribution <br/> If the distribution is uniform, only one parameter, the maximum, is needed. For a normal distribution, two parameters, the mean and standard deviation, are required.</dd> 
<dt><b>minimum</b>=<i>float</i></dt> 
<dd>Minimum deviation in map units <br/> Default: <i>0.0</i></dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed value for the random number generator <br/> Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.perturb</i> reads a vector map of points and writes the same points but <i>perturbs</i> the eastings and northings by adding either a uniform or normal delta value. Perturbation means that a variating spatial deviation is added to the coordinates.</p> <h2>NOTES</h2>
<p>The uniform distribution is always centered about zero. The associated <i>parameter</i> is constrained to be positive and specifies the maximum of the distribution; the minimum is the negation of that parameter. Do perturb into a ring around the center, the <i>minimum</i> parameter can be used.</p>
<p>Usually, the mean (first parameter) of the normal distribution is zero (i.e., the distribution is centered at zero). The standard deviation (second parameter) is naturally constrained to be positive.</p>
<p>Output vector points are not guaranteed to be contained within the current geographic region.</p> <h2>EXAMPLES</h2> <h3>Random, uniformly distributed selection</h3>
<p>To create a random, uniformly distributed selection of possible new points with a radius of 100,000 map units, use the following command: <br/>
</p>
<pre>v.perturb input=comm_colleges output=uniform_perturb parameters=100000
</pre>
<p>Your map should look similar to this figure: <br/> <i>Figure: Map showing the actual community college points and uniformly</i> <i>random chosen points.</i></p> <h3>Normal distributed selection</h3>
<p>For a normal distribution with a mean of 5000 and standard deviation of 2000, use the following command: <br/>
</p>
<pre>v.perturb input=comm_colleges output=normal_perturb distribution=normal parameters=5000,2000
</pre><p><i>Figure: Map showing the actual community college points and normally</i> <i>random chosen and colored points. Notice that each point is closer</i> <i>to the original point.</i></p> <h3>Normal distributed selection with a minimum value</h3>
<p>In order to include a minimum value of 500, use the following command: <br/>
</p>
<pre>v.perturb input=comm_colleges output=min_perturb distribution=normal parameters=100000,1000 minimum=500
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.random,</i> <i>v.univar</i> <i></i></p> <h2>AUTHORS</h2>
<p>James Darrell McCauley <br/> when he was at: Agricultural Engineering Purdue University</p>
<p>Random number generators originally written in FORTRAN by Wes Peterson and translated to C using <i>f2c</i>.</p> <h2>SOURCE CODE</h2>
<p>Available at: v.perturb source code (history)</p>
<p>Latest change: Sunday Jul 27 05:53:30 2025 in commit: da409580ef15011f3bac379c76d41101c9e36347</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
