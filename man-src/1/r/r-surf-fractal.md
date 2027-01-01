---
title: "r.surf.fractal(1)"
name: "r-surf-fractal"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-surf-fractal/"
description: "r.surf.fractal – Creates a fractal surface of a given fractal dimension."
---

<p><i></i><b>r.surf.fractal</b> - Creates a fractal surface of a given fractal dimension.</p> <h2>KEYWORDS</h2>
<p>raster, surface, fractal</p> <h2>SYNOPSIS</h2>
<p>r.surf.fractal r.surf.fractal --help r.surf.fractal output=name [dimension=float] [number=integer] [seed=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>dimension</b>=<i>float</i></dt> 
<dd>Fractal dimension of surface (2 &lt; D &lt; 3) <br/> Default: <i>2.05</i></dd> 
<dt><b>number</b>=<i>integer</i></dt> 
<dd>Number of intermediate images to produce <br/> Default: <i>0</i></dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed value for the random number generator <br/> Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>r.surf.fractal</b> creates a fractal surface of a given fractal dimension. It uses the spectral synthesis method. The module can create intermediate layers showing the build up of different spectral coefficients (see Saupe, pp.106-107 for an example of this).</p>
<p>This module generates naturally looking synthetical elevation models (DEM).</p> <h2>NOTE</h2>
<p>This module requires the FFTW library for computing Discrete Fourier Transforms.</p> <h2>EXAMPLE</h2>
<p>Generate surface using fractals in selected region, set color table and display with shade. <br/>
</p>
<pre>g.region -p raster=elevation
r.surf.fractal output=fractals
r.colors map=fractals color=byr
r.relief input=fractals output=fractals_shade
d.mon wx0
d.shade shade=fractals_shade color=fractals b=50
</pre><p>Artificial surface created with fractals <br/> Compare results when using different fractal dimensions: <br/>
</p>
<pre># D=2.0005
g.region -dp
r.surf.fractal out=dem_d2_0005 dim=2.0005
r.info -r dem_d2_0005
r.mapcalc &quot;dem_d2_0005_final = 1.0 * dem_d2_0005 + abs(min(dem_d2_0005))&quot;
r.colors dem_d2_0005_final color=terrain
r.slope.aspect dem_d2_0005_final aspect=dem_d2_0005_final_as
# D=2.90
r.surf.fractal out=dem_d2_90 dim=2.90
r.info -r dem_d2_90
r.mapcalc &quot;dem_d2_90_final = 1.0 * dem_d2_90 + abs(min(dem_d2_90))&quot;
r.colors dem_d2_90_final color=terrain
r.slope.aspect dem_d2_90_final aspect=dem_d2_90_final_as
</pre><p>Artificial DEMs created with fractals: <br/> top: fractal dimension d=2.0005 (left: elevation map, right: aspect map) <br/> top: fractal dimension d=2.90 (left: elevation map, right: aspect map)</p> <h2>REFERENCES</h2>
<p>Saupe, D. (1988) Algorithms for random fractals, in Barnsley M., Devaney R., Mandelbrot B., Peitgen, H-O., Saupe D., and Voss R. (1988) The Science of Fractal Images, Ch. 2, pp.71-136. London: Springer-Verlag.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.surf.contour,</i> <i>r.surf.idw,</i> <i>r.surf.gauss,</i> <i>r.surf.random,</i> <i>v.surf.idw,</i> <i>v.surf.rst</i> <i></i></p> <h2>AUTHOR</h2>
<p>Jo Wood, Midlands Regional Research Laboratory (ASSIST), University of Leicester</p> <h2>SOURCE CODE</h2>
<p>Available at: r.surf.fractal source code (history)</p>
<p>Latest change: Wednesday Feb 04 09:35:39 2026 in commit: 951c345cdf558c719d1ee1c4806f942283a875d1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
