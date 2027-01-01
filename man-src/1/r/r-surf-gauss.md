---
title: "r.surf.gauss(1)"
name: "r-surf-gauss"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-surf-gauss/"
description: "r.surf.gauss – Generates a raster map using gaussian random number generator. Mean and standard deviation of gaussian deviates can be expressed by the user."
---

<p><i></i><b>r.surf.gauss</b> - Generates a raster map using gaussian random number generator. <br/> Mean and standard deviation of gaussian deviates can be expressed by the user.</p> <h2>KEYWORDS</h2>
<p>raster, surface, random</p> <h2>SYNOPSIS</h2>
<p>r.surf.gauss r.surf.gauss --help r.surf.gauss output=name [mean=float] [sigma=float] [seed=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>mean</b>=<i>float</i></dt> 
<dd>Distribution mean <br/> Default: <i>0.0</i></dd> 
<dt><b>sigma</b>=<i>float</i></dt> 
<dd>Standard deviation <br/> Default: <i>1.0</i></dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed value for the random number generator <br/> Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.surf.gauss</i> produces a raster map of Gaussian deviates whose mean and standard deviation can be expressed by the user. It uses a Gaussian random number generator. It is essentially the same as <i>r.surf.random</i>, but uses a Gaussian random number generator instead.</p> <h2>EXAMPLE</h2>
<pre>g.region -p n=228500 s=215000 w=630000 e=645000 res=10
r.surf.gauss out=gauss mean=0 sigma=10
# check result
r.univar gauss
</pre><p><i>Figure: Random Gaussian surface example (mean: 0; sigma: 10)</i></p>
<p>With the histogram tool the cell values versus count can be shown.</p>
<p><i>Figure: Histogram of random Gaussian surface example (mean: 0; sigma: 10)</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.surf.contour,</i> <i>r.surf.fractal,</i> <i>r.surf.idw,</i> <i>r.surf.random,</i> <i>v.surf.rst</i> <i></i></p> <h2>AUTHOR</h2>
<p>Jo Wood, ASSIST’s home</p> <h2>SOURCE CODE</h2>
<p>Available at: r.surf.gauss source code (history)</p>
<p>Latest change: Thursday Mar 06 19:23:31 2025 in commit: 5fd4234a4f6ab09eb244c67111a1db2d84b6d0fe</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
