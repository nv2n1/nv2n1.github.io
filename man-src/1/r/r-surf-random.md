---
title: "r.surf.random(1)"
name: "r-surf-random"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-surf-random/"
description: "r.surf.random – Produces a raster surface map of uniform random deviates with defined range."
---

<p><i></i><b>r.surf.random</b> - Produces a raster surface map of uniform random deviates with defined range.</p> <h2>KEYWORDS</h2>
<p>raster, surface, random</p> <h2>SYNOPSIS</h2>
<p>r.surf.random r.surf.random --help r.surf.random [-i] output=name [min=float] [max=float] [seed=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Create an integer raster map</dd> 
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
<dt><b>min</b>=<i>float</i></dt> 
<dd>Minimum random value <br/> Default: <i>0</i></dd> 
<dt><b>max</b>=<i>float</i></dt> 
<dd>Maximum random value <br/> Default: <i>100</i></dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed value for the random number generator <br/> Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>r.surf.random</b> produces a raster map layer of uniform random deviates whose range can be expressed by the user. It is essentially the same as <i>r.surf.gauss</i>, but uses a linear random number generator instead. It uses the random number generator drand48() or rand(), depending on the user’s platform.</p> <h2>EXAMPLE</h2>
<pre>g.region -p n=228500 s=215000 w=630000 e=645000 res=10
r.surf.random out=random min=0 max=100
# check result
r.univar random
</pre><p><i>Figure: Random surface example (min: 10; max: 100)</i></p>
<p>With the histogram tool the cell values versus count can be shown.</p>
<p><i>Figure: Histogram of random surface example (min: 10; max: 100)</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.random.surface,</i> <i>r.surf.contour,</i> <i>r.surf.fractal,</i> <i>r.surf.gauss,</i> <i>r.surf.idw,</i> <i>v.surf.rst</i> <i></i></p> <h2>AUTHOR</h2>
<p>Jo Wood <br/> Midlands Regional Research Laboratory (ASSIST) <br/> University of Leicester <br/> <i>October 1991</i></p> <h2>SOURCE CODE</h2>
<p>Available at: r.surf.random source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
