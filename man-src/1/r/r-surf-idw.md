---
title: "r.surf.idw(1)"
name: "r-surf-idw"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-surf-idw/"
description: "r.surf.idw – Provides surface interpolation from raster point data by Inverse Distance Squared Weighting."
---

<p><i></i><b>r.surf.idw</b> - Provides surface interpolation from raster point data by Inverse Distance Squared Weighting.</p> <h2>KEYWORDS</h2>
<p>raster, surface, interpolation, IDW</p> <h2>SYNOPSIS</h2>
<p>r.surf.idw r.surf.idw --help r.surf.idw [-e] input=name output=name [npoints=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Output is the interpolation error</dd> 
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
<dd>Name for output raster map</dd> 
<dt><b>npoints</b>=<i>integer</i></dt> 
<dd>Number of interpolation points <br/> Default: <i>12</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.surf.idw</i> fills a grid cell (raster) matrix with interpolated values generated from input raster data points. It uses a numerical approximation technique based on distance squared weighting of the values of nearest data points. The number of nearest data points used to determined the interpolated value of a cell can be specified by the user (default: 12 nearest data points).</p>
<p>If there is a current working mask, it applies to the output raster map. Only those cells falling within the mask will be assigned interpolated values. The search procedure for the selection of nearest neighboring points will consider all input data, without regard to the mask. The <b>-e</b> flag is the error analysis option that interpolates values only for those cells of the input raster map which have non-zero values and outputs the difference (see NOTES below).</p>
<p>The <b>npoints</b> parameter defines the number of nearest data points used to determine the interpolated value of an output raster cell.</p> <h2>NOTES</h2>
<p><i>r.surf.idw</i> is a surface generation utility which uses inverse distance squared weighting (as described in <i>Applied Geostatistics</i> by E. H. Isaaks and R. M. Srivastava, Oxford University Press, 1989) to assign interpolated values. The implementation includes a customized data structure somewhat akin to a sparse matrix which enhances the efficiency with which nearest data points are selected. For latitude/longitude projections, distances are calculated from point to point along a geodesic.</p>
<p>Unlike <i>r.surf.idw2</i> (addon), which processes all input data points in each interpolation cycle, <i>r.surf.idw</i> attempts to minimize the number of input data for which distances must be calculated. Execution speed is therefore a function of the search effort, and does not increase appreciably with the number of input data points.</p>
<p><i>r.surf.idw</i> will generally outperform <i>r.surf.idw2</i> except when the input data layer contains few non-zero data, i.e. when the cost of the search exceeds the cost of the additional distance calculations performed by <i>r.surf.idw2</i>. The relative performance of these utilities will depend on the comparative speed of boolean, integer and floating point operations on a particular platform.</p>
<p>Worst case search performance by <i>r.surf.idw</i> occurs when the interpolated cell is located outside of the region in which input data are distributed. It therefore behooves the user to employ a mask when geographic region boundaries include large areas outside the general extent of the input data.</p>
<p>The degree of smoothing produced by the interpolation will increase relative to the number of nearest data points considered. The utility may be used with regularly or irregularly spaced input data. However, the output result for the former may include unacceptable nonconformities in the surface pattern.</p> <h3>Surface-generation error analysis</h3>
<p>The <b>-e</b> flag option provides a standard surface-generation error analysis facility. It produces an output raster map of the difference of interpolated values minus input values for those cells whose input data are non-zero. For each interpolation cycle, the known value of the cell under consideration is ignored, and the remaining input values are used to interpolate a result. The output raster map may be compared to the input raster map to analyze the distribution of interpolation error. This procedure may be helpful in choosing the number of nearest neighbors considered for surface generation.</p> <h2>KNOWN ISSUES</h2>
<p>Module <i>r.surf.idw</i> works only for integer (CELL) raster maps.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.surf.contour,</i> <i>r.surf.gauss,</i> <i>r.surf.fractal,</i> <i>r.surf.random,</i> <i>v.surf.idw,</i> <i>v.surf.rst</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHOR</h2>
<p>Greg Koerper <br/> Global Climate Research Project <br/> U.S. EPA Environmental Research Laboratory <br/> 200 S.W. 35th Street, JSB <br/> Corvallis, OR 97333</p> <h2>SOURCE CODE</h2>
<p>Available at: r.surf.idw source code (history)</p>
<p>Latest change: Tuesday Dec 23 23:30:51 2025 in commit: 2550be39b3524cf105ce856cb27ac8efaeef1bfb</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
