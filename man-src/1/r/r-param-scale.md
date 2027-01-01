---
title: "r.param.scale(1)"
name: "r-param-scale"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-param-scale/"
description: "r.param.scale – Extracts terrain parameters from a DEM. Uses a multi-scale approach by taking fitting quadratic parameters to any size window (via least squares)."
---

<p><i></i><b>r.param.scale</b> - Extracts terrain parameters from a DEM. <br/> Uses a multi-scale approach by taking fitting quadratic parameters to any size window (via least squares).</p> <h2>KEYWORDS</h2>
<p>raster, geomorphology, terrain, elevation, landform</p> <h2>SYNOPSIS</h2>
<p>r.param.scale r.param.scale --help r.param.scale [-c] input=name output=name [slope_tolerance=float] [curvature_tolerance=float] [size=integer] [method=string] [exponent=float] [zscale=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Constrain model through central window cell</dd> 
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
<dd>Name for output raster map containing morphometric parameter</dd> 
<dt><b>slope_tolerance</b>=<i>float</i></dt> 
<dd>Slope tolerance that defines a ’flat’ surface (degrees) <br/> Default: <i>1.0</i></dd> 
<dt><b>curvature_tolerance</b>=<i>float</i></dt> 
<dd>Curvature tolerance that defines ’planar’ surface <br/> Default: <i>0.0001</i></dd> 
<dt><b>size</b>=<i>integer</i></dt> 
<dd>Size of processing window (odd number only) <br/> Options: <i>3-499</i> <br/> Default: <i>3</i></dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Morphometric parameter in ’size’ window to calculate <br/> Options: <i>elev, slope, aspect, profc, planc, longc, crosc, minic, maxic, feature</i> <br/> Default: <i>elev</i></dd> 
<dt><b>exponent</b>=<i>float</i></dt> 
<dd>Exponent for distance weighting (0.0-4.0) <br/> Default: <i>0.0</i></dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Vertical scaling factor <br/> Default: <i>1.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.param.scale</i> extracts terrain parameters from a digital elevation model. Uses a multi-scale approach by fitting a bivariate quadratic polynomial to a given window size using least squares.</p>
<p>The module calculates the following parameters (terminology is from Wood, 1996 with related terminology used in other GRASS modules listed in brackets):</p> <ul> <li><i>elev</i>: Generalised elevation value (for resampling purposes at different scale)</li> <li><i>slope</i>: Magnitude of maximum gradient (steepest slope angle)</li> <li><i>aspect</i>: Direction of maximum gradient (steepest slope direction=flow direction)</li> <li><i>profc</i>: profile curvature (curvature intersecting with the plane defined by <i>Z</i> axis and maximum gradient direction). Positive values describe convex profile curvature, negative values concave profile curvature.</li> <li><i>planc</i>: plan curvature (horizontal curvature, intersecting with the <i>XY</i> plane)</li> <li><i>longc</i>: longitudinal curvature (profile curvature intersecting with the plane defined by the surface normal and maximum gradient direction)</li> <li><i>crosc</i>: cross-sectional curvature (tangential curvature intersecting with the plane defined by the surface normal and a tangent to the contour - perpendicular to maximum gradient direction)</li> <li><i>maxic</i>: maximum curvature (can be in any direction)</li> <li><i>minic</i>: minimum curvature (in direction perpendicular to the direction of of maximum curvature)</li> <li><i>feature</i>: Morphometric features: peaks, ridges, passes, channels, pits and planes</li>
</ul> <h2>NOTES</h2>
<p>In <i>r.param.scale</i> the direction of maximum gradient (considered downslope) is stored as (West is 0 degree, East is +/- 180 degree):</p> <ul> <li>0..+180 degree from West to North to East</li> <li>0..-180 degree from West to South to East</li>
</ul><p>Note that the aspect map is calculated differently from <i>r.slope.aspect</i>.</p><h2>EXAMPLE</h2>
<p>The next commands will create a geomorphological map of the Spearfish sample dataset region: <br/>
</p>
<pre>g.region raster=elevation.10m -p
r.param.scale in=elevation.10m output=morphology method=feature size=9
</pre><p><i>Figure: Geomorphological map of a subregion in the Spearfish (SD) area</i></p> <h2>TODO</h2>
<p>Fix bug when `constrain through central cell’ option selected. Create color tables for all output files (presently only on features).</p> <h2>REFERENCES</h2> <ul> <li>Wood, J. (1996): The Geomorphological characterisation of Digital Elevation Models. Diss., Department of Geography, University of Leicester, U.K <br/> online at: http://hdl.handle.net/2381/34503</li> <li>Java Code in LandSerf that implements the same procedure</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.geomorphon,</i> <i>r.slope.aspect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Jo Wood - ASSIST’s home</p>
<p>Update to FP 3/2002: L. Potrich, M. Neteler, S. Menegon (ITC-irst)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.param.scale source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
