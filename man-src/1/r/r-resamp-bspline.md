---
title: "r.resamp.bspline(1)"
name: "r-resamp-bspline"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-resamp-bspline/"
description: "r.resamp.bspline – Performs bilinear or bicubic spline interpolation with Tykhonov regularization."
---

<p><i></i><b>r.resamp.bspline</b> - Performs bilinear or bicubic spline interpolation with Tykhonov regularization.</p> <h2>KEYWORDS</h2>
<p>raster, surface, resample, interpolation, splines, bilinear, bicubic, no-data filling</p> <h2>SYNOPSIS</h2>
<p>r.resamp.bspline r.resamp.bspline --help r.resamp.bspline [-nc] input=name output=name [grid=name] [mask=name] [ew_step=float] [ns_step=float] [method=string] [lambda=float] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Only interpolate null cells in input raster map</dd> 
<dt><b>-c</b></dt> 
<dd>Find the best Tykhonov regularizing parameter using a &quot;leave-one-out&quot; cross validation method</dd> 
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
<dt><b>grid</b>=<i>name</i></dt> 
<dd>Name for output vector map with interpolation grid</dd> 
<dt><b>mask</b>=<i>name</i></dt> 
<dd>Name of raster map to use for masking <br/> Only cells that are not NULL and not zero are interpolated</dd> 
<dt><b>ew_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the east-west direction. Default: 1.5 * ewres.</dd> 
<dt><b>ns_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the north-south direction. Default: 1.5 * nsres.</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Spline interpolation algorithm <br/> Options: <i>bilinear, bicubic</i> <br/> Default: <i>bicubic</i> <br/> <b>bilinear</b>: Bilinear interpolation <br/> <b>bicubic</b>: Bicubic interpolation</dd> 
<dt><b>lambda</b>=<i>float</i></dt> 
<dd>Tykhonov regularization parameter (affects smoothing) <br/> Default: <i>0.01</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.resamp.bspline</i> performs a bilinear/bicubic spline interpolation with Tykhonov regularization. The input is a raster surface map, e.g. elevation, temperature, precipitation etc. Output is a raster map. Optionally, only input NULL cells are interpolated, useful to fill NULL cells, an alternative to <i>r.fillnulls</i>. Using the <b>-n</b> flag to only interpolate NULL cells will considerably speed up the module.</p>
<p>The input raster map is read at its native resolution, the output raster map will be produced for the current computational region set with <i>g.region</i>. A raster mask, if present, will be respected. Masked values will be treated like other NULL cells in both the input and output maps.</p>
<p>Spline step values <b>ew_step</b> for the east-west direction and <b>ns_step</b> for the north-south direction should not be smaller than the east-west and north-south resolutions of the input map. For a raster map without NULL cells, 1 * resolution can be used, but check for undershoots and overshoots. For very large areas with missing values (NULL cells), larger spline step values may be required, but most of the time the defaults (1.5 x resolution) should be fine.</p>
<p>The Tykhonov regularization parameter (<b>lambda</b>) acts to smooth the interpolation. With a small <b>lambda</b>, the interpolated surface closely follows observation points; a larger value will produce a smoother interpolation. Reasonable values are 0.0001, 0.001, 0.005, 0.01, 0.02, 0.05, 0.1 (needs more testing). For seamless NULL cell interpolation, a small value is required. The default <b>lambda</b> value is set to 0.01.</p>
<p>From a theoretical perspective, the interpolating procedure takes place in two parts: the first is an estimate of the linear coefficients of a spline function; these are derived from the observation points using a least squares regression; the second is the computation of the interpolated surface (or interpolated vector points). As used here, the splines are 2D piece-wise non-zero polynomial functions calculated within a limited 2D area. The length of each spline step is defined by <b>ew_step</b> for the east-west direction and <b>ns_step</b> for the north-south direction. For optimal performance, the spline step values should be no less than the east-west and north-south resolutions of the input map. Each non-NULL cell observation is modeled as a linear function of the non-zero splines in the area around the observation. The least squares regression predicts the coefficients of these linear functions. Regularization avoids the need to have one one observation and one coefficient for each spline (in order to avoid instability).</p>
<p>A cross validation &quot;leave-one-out&quot; analysis is available to help to determine the optimal <b>lambda</b> value that produces an interpolation that best fits the original observation data. The more points used for cross-validation, the longer the time needed for computation. Empirical testing indicates a threshold of a maximum of 100 points is recommended. Note that cross validation can run very slowly if more than 100 observations are used. The cross-validation output reports <i>mean</i> and <i>rms</i> of the residuals from the true point value and the estimated from the interpolation for a fixed series of <b>lambda</b> values. No vector nor raster output will be created when cross-validation is selected.</p> <h2>EXAMPLES</h2> <h3>Basic interpolation</h3>
<pre>r.resamp.bspline input=raster_surface output=interpolated_surface method=bicubic
</pre>
<p>A bicubic spline interpolation will be done and a raster map with estimated (i.e., interpolated) values will be created.</p> <h3>Interpolation of NULL cells and patching</h3>
<p>General procedure: <br/>
</p>
<pre># set region to area with NULL cells, align region to input map
g.region n=north s=south e=east w=west align=input -p
# interpolate NULL cells
r.resamp.bspline -n input=input_raster output=interpolated_nulls method=bicubic
# set region to area with NULL cells, align region to input map
g.region raster=input -p
# patch original map and interpolated NULLs
r.patch input=input_raster,interpolated_nulls output=input_raster_gapfilled
</pre> <h3>Interpolation of NULL cells and patching (NC data)</h3>
<p>In this example, the SRTM elevation map in the North Carolina sample dataset is filtered for outlier elevation values; missing pixels are then re-interpolated to obtain a complete elevation map: <br/>
</p>
<pre>g.region raster=elev_srtm_30m -p
d.mon wx0
d.histogram elev_srtm_30m
r.univar -e elev_srtm_30m
# remove too low elevations (esp. lakes)
# Threshold: thresh = Q1 - 1.5 * (Q3 - Q1)
r.mapcalc &quot;elev_srtm_30m_filt = if(elev_srtm_30m &lt; 50.0, null(), elev_srtm_30m)&quot;
# verify
d.histogram elev_srtm_30m_filt
d.erase
d.rast elev_srtm_30m_filt
r.resamp.bspline -n input=elev_srtm_30m_filt output=elev_srtm_30m_complete \
  method=bicubic
d.histogram elev_srtm_30m_complete
d.rast elev_srtm_30m_complete
</pre> <h3>Estimation of <b>lambda</b> parameter with a cross validation process</h3>
<p>A random sample of points should be generated first with <i>r.random</i>, and the current region should not include more than 100 non-NULL random cells. <br/>
</p>
<pre>r.resamp.bspline -c input=input_raster
</pre> <h2>REFERENCES</h2> <ul> <li>Brovelli M. A., Cannata M., and Longoni U.M., 2004, LIDAR Data Filtering and DTM Interpolation Within GRASS, Transactions in GIS, April 2004, vol. 8, iss. 2, pp. 155-174(20), Blackwell Publishing Ltd</li> <li>Brovelli M. A. and Cannata M., 2004, Digital Terrain model reconstruction in urban areas from airborne laser scanning data: the method and an example for Pavia (Northern Italy). Computers and Geosciences 30, pp.325-331</li> <li>Brovelli M. A e Longoni U.M., 2003, Software per il filtraggio di dati LIDAR, Rivista dell’Agenzia del Territorio, n. 3-2003, pp. 11-22 (ISSN 1593-2192)</li> <li>Antolin R. and Brovelli M.A., 2007, LiDAR data Filtering with GRASS GIS for the Determination of Digital Terrain Models. Proceedings of Jornadas de SIG Libre, Girona, España. CD ISBN: 978-84-690-3886-9</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.fillnulls,</i> <i>r.resamp.rst,</i> <i>r.resamp.interp,</i> <i>v.surf.bspline</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHORS</h2>
<p>Markus Metz <br/> based on <i>v.surf.bspline</i> by <br/> Maria Antonia Brovelli, Massimiliano Cannata, Ulisse Longoni, Mirko Reguzzoni, Roberto Antolin</p> <h2>SOURCE CODE</h2>
<p>Available at: r.resamp.bspline source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
