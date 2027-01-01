---
title: "r.fillnulls(1)"
name: "r-fillnulls"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-fillnulls/"
description: "r.fillnulls – Fills no-data areas in raster maps using spline interpolation."
---

<p><i></i><b>r.fillnulls</b> - Fills no-data areas in raster maps using spline interpolation.</p> <h2>KEYWORDS</h2>
<p>raster, surface, elevation, interpolation, splines, no-data filling</p> <h2>SYNOPSIS</h2>
<p>r.fillnulls r.fillnulls --help r.fillnulls input=name output=name method=string [tension=float] [smooth=float] [edge=integer] [npmin=integer] [segmax=integer] [lambda=float] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Interpolation method to use <br/> Options: <i>bilinear, bicubic, rst</i> <br/> Default: <i>rst</i></dd> 
<dt><b>tension</b>=<i>float</i></dt> 
<dd>Spline tension parameter <br/> Default: <i>40.</i></dd> 
<dt><b>smooth</b>=<i>float</i></dt> 
<dd>Spline smoothing parameter <br/> Default: <i>0.1</i></dd> 
<dt><b>edge</b>=<i>integer</i></dt> 
<dd>Width of hole edge used for interpolation (in cells) <br/> Options: <i>2-100</i> <br/> Default: <i>3</i></dd> 
<dt><b>npmin</b>=<i>integer</i></dt> 
<dd>Minimum number of points for approximation in a segment (&gt;segmax) <br/> Options: <i>2-10000</i> <br/> Default: <i>600</i></dd> 
<dt><b>segmax</b>=<i>integer</i></dt> 
<dd>Maximum number of points in a segment <br/> Options: <i>2-10000</i> <br/> Default: <i>300</i></dd> 
<dt><b>lambda</b>=<i>float</i></dt> 
<dd>Tykhonov regularization parameter (affects smoothing) <br/> Used in bilinear and bicubic spline interpolation <br/> Default: <i>0.01</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.fillnulls</i> fills NULL pixels (no data areas) in input raster map and stores filled data to a new output raster map. The fill areas are interpolated from the no data area boundaries buffer using <i>v.surf.rst</i> regularized spline interpolation with tension (<b>method=rst</b>) or <i>r.resamp.bspline</i> cubic or linear spline interpolation with Tykhonov regularization.</p> <h2>NOTES</h2>
<p>Each area boundary buffer is set to three times the map resolution to get nominally three points around the edge. This way the algorithm interpolates into the hole with a trained slope and curvature at the edges, in order to avoid that such a flat plane is generated in a hole. The width of edge area can be adjusted by changing the edge parameter.</p>
<p>During the interpolation following warning may occur when using the RST method:</p>
<p> Warning: strip exists with insufficient data <br/> Warning: taking too long to find points for interpolation--please change the region to area where your points are</p>
<p>This warning is generated if large data holes exist within the surface. As the idea of <i>r.fillnulls</i> is to fill such holes, the user may ignore the warning. The interpolation will be continued. However, the user may pay attention to below notes.</p>
<p>If interpolation fails, temporary raster and vector maps are left in place to allow unfilled map holes (NULL areas) to be identified and manually repaired.</p>
<p>When using the default RST method, the algorithm is based on <i>v.surf.rst</i> regularized splines with tension interpolation module which interpolates the raster cell values for NULL data areas from the boundary values of the NULL data area. An eventual raster mask is respected during the NULL data area(s) filling. The interpolated values are patched into the NULL data area(s) of the input map and saved into a new raster map. Otherwise, either the linear or cubic spline interpolation with Tykhonov regularization can be selected (based on <i>r.resamp.bspline</i>).</p> <h2>WARNING</h2>
<p>Depending on the shape of the NULL data area(s) problems may occur due to an insufficient number of input cell values for the interpolation process. Most problems will occur if a NULL data area reaches a large amount of the map boundary. The user will have to carefully check the result using <i>r.mapcalc</i> (generating a difference map to the input map and applying the &quot;differences&quot; color table with <i>r.colors</i>) and/or to query individual cell values.</p>
<p>RST method stores temporary maps on hard disk. It will require at least as much free space as one extra input raster map takes.</p> <h2>EXAMPLE</h2>
<p>In this example, the SRTM elevation map in the North Carolina sample dataset is filtered for outlier elevation values; missing pixels are then re-interpolated to obtain a complete elevation map: <br/>
</p>
<pre>g.region raster=elev_srtm_30m -p
d.mon wx0
d.histogram elev_srtm_30m
# remove SRTM outliers, i.e. SRTM below 50m (esp. lakes), leading to no data areas
r.mapcalc &quot;elev_srtm_30m_filt = if(elev_srtm_30m &lt; 50.0, null(), elev_srtm_30m)&quot;
d.histogram elev_srtm_30m_filt
d.rast elev_srtm_30m_filt
# using the default RST method to fill these holes in DEM
r.fillnulls input=elev_srtm_30m_filt output=elev_srtm_30m_rst tension=20
# using the bilinear method to fill these holes in DEM
r.fillnulls input=elev_srtm_30m_filt output=elev_srtm_30m_bilin method=bilinear
d.histogram elev_srtm_30m_rst
d.rast elev_srtm_30m_rst
d.erase
d.histogram elev_srtm_30m_bilin
d.rast elev_srtm_30m_bilin
r.mapcalc &quot;diff_rst_bilin = elev_srtm_30m_rst - elev_srtm_30m_bilin&quot;
r.colors diff_rst_bilin color=differences
r.univar -e diff_rst_bilin
d.erase
d.rast diff_rst_bilin
d.legend diff_rst_bilin
</pre> <h2>REFERENCES</h2> <ul> <li>Mitas, L., Mitasova, H., 1999, Spatial Interpolation. In: P.Longley, M.F. Goodchild, D.J. Maguire, D.W.Rhind (Eds.), Geographical Information Systems: Principles, Techniques, Management and Applications, Wiley, pp.481-492</li> <li>Mitasova H., Mitas L.,  Brown W.M.,  D.P. Gerdes, I. Kosinovsky, Baker, T.1995, Modeling spatially and temporally distributed phenomena: New methods and tools for GRASS GIS. <i>International Journal of</i> <i>GIS</i>, 9 (4), special issue on Integrating GIS and Environmental modeling, 433-446.</li> <li>Mitasova H. and Mitas L. 1993: Interpolation by Regularized Spline with Tension: I. Theory and Implementation, <i>Mathematical Geology</i> 25, 641-655.</li> <li>Mitasova H. and Hofierka L. 1993: Interpolation by Regularized Spline with Tension: II. Application to Terrain Modeling and Surface Geometry Analysis, <i>Mathematical Geology</i> 25, 657-667.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.fill.dir,</i> <i>r.mapcalc,</i> <i>r.resamp.bspline,</i> <i>v.surf.bspline,</i> <i>v.surf.rst,</i> <i>v.fill.holes</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Neteler, University of Hannover and Fondazione Edmund Mach <br/> Improvement by Hamish Bowman, NZ</p> <h2>SOURCE CODE</h2>
<p>Available at: r.fillnulls source code (history)</p>
<p>Latest change: Friday Mar 07 23:20:43 2025 in commit: b94776ae711b613e98849395a1b4635336af9479</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
