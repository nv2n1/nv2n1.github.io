---
title: "v.surf.bspline(1)"
name: "v-surf-bspline"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-surf-bspline/"
description: "v.surf.bspline – Performs bicubic or bilinear spline interpolation with Tykhonov regularization."
---

<p><i></i><b>v.surf.bspline</b> - Performs bicubic or bilinear spline interpolation with Tykhonov regularization.</p> <h2>KEYWORDS</h2>
<p>vector, surface, interpolation, LIDAR</p> <h2>SYNOPSIS</h2>
<p>v.surf.bspline v.surf.bspline --help v.surf.bspline [-ce] input=name [layer=string] [column=name] [sparse_input=name] [output=name] [raster_output=name] [mask=name] [ew_step=float] [ns_step=float] [method=string] [lambda_i=float] [solver=name] [maxit=integer] [error=float] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Find the best Tykhonov regularizing parameter using a &quot;leave-one-out&quot; cross validation method</dd> 
<dt><b>-e</b></dt> 
<dd>Estimate point density and distance <br/> Estimate point density and distance in map units for the input vector points within the current region extents and quit</dd> 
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
<dd>Name of input vector point map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of the attribute column with values to be used for approximation <br/> If not given and input is 3D vector map then z-coordinates are used.</dd> 
<dt><b>sparse_input</b>=<i>name</i></dt> 
<dd>Name of input vector map with sparse points <br/> Or data source for direct OGR access</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map</dd> 
<dt><b>raster_output</b>=<i>name</i></dt> 
<dd>Name for output raster map</dd> 
<dt><b>mask</b>=<i>name</i></dt> 
<dd>Raster map to use for masking (applies to raster output only) <br/> Only cells that are not NULL and not zero are interpolated</dd> 
<dt><b>ew_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the east-west direction <br/> Default: 4 * east-west resolution</dd> 
<dt><b>ns_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the north-south direction <br/> Default: 4 * north-south resolution</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Spline interpolation algorithm <br/> Options: <i>bilinear, bicubic</i> <br/> Default: <i>bilinear</i> <br/> <b>bilinear</b>: Bilinear interpolation <br/> <b>bicubic</b>: Bicubic interpolation</dd> 
<dt><b>lambda_i</b>=<i>float</i></dt> 
<dd>Tykhonov regularization parameter (affects smoothing) <br/> Default: <i>0.01</i></dd> 
<dt><b>solver</b>=<i>name</i></dt> 
<dd>The type of solver which should solve the symmetric linear equation system <br/> Options: <i>cholesky, cg</i> <br/> Default: <i>cholesky</i></dd> 
<dt><b>maxit</b>=<i>integer</i></dt> 
<dd>Maximum number of iteration used to solve the linear equation system <br/> Default: <i>10000</i></dd> 
<dt><b>error</b>=<i>float</i></dt> 
<dd>Error break criteria for iterative solver <br/> Default: <i>0.000001</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.surf.bspline</i> performs a bilinear/bicubic spline interpolation with Tykhonov regularization. The <b>input</b> is a 2D or 3D vector <i>point</i> layer. Values to interpolate can be the z values of 3D points or the values in a user-specified attribute column in a 2D or 3D vector layer. Output can be a raster (<b>raster_output</b>) or vector (<b>output</b>) layer. Optionally, a &quot;sparse point&quot; vector layer can be input which indicates the location of <b>output</b> vector points.</p> <h2>NOTES</h2>
<p>From a theoretical perspective, the interpolating procedure takes place in two parts: the first is an estimate of the linear coefficients of a spline function, which is derived from the observation points using a least squares regression. The second is the computation of the interpolated surface or interpolated vector points. As used here, the splines are 2D piece-wise non-zero polynomial functions calculated within a limited, 2D area. The length, in mapping units, of each spline step is defined by <b>ew_step</b> for the east-west direction and <b>ns_step</b> for the north-south direction. For optimal performance, the length of spline step should be no less than the distance between observation points. Each vector point observation is modeled as a linear function of the non-zero splines in the area around the observation. The least squares regression predicts the coefficients of these linear functions. Regularization avoids the need to have one observation and one coefficient for each spline (in order to avoid instability).</p>
<p>With regularly distributed data points, a spline step corresponding to the maximum distance between two points in both the east and north directions is sufficient. However, data points are often not regularly distributed and require statistical regularization or estimation. In such cases, v.surf.bspline will attempt to minimize the gradient of bilinear splines or the curvature of bicubic splines in areas lacking point observations. As a general rule, the spline step length should be greater than the mean distance between observation points (twice the distance between points is a good starting point). Separate east-west and north-south spline step length arguments allows the user to account for some degree of anisotropy in the distribution of observation points. Short spline step lengths, especially spline step lengths that are less than the distance between observation points, can greatly increase the processing time.</p>
<p>The maximum number of splines for each direction at each time is fixed, regardless of the spline step length. As the total number of splines increases (i.e., with small spline step lengths), the region is automatically split into subregions for interpolation. Each subregion can contain no more than 150x150 splines. To avoid subregion boundary problems, subregions are created to partially overlap each other. A weighted mean of observations, based on point locations, is calculated within each subregion.</p>
<p>The Tykhonov regularization parameter, <b>lambda_i</b>, acts to smooth the interpolation. With a small <b>lambda_i</b>, the interpolated surface closely follows observation points; a larger value will produce a smoother interpolation.</p>
<p>The input can be a 2D or 3D point vector layer. If input is 3D and <b>column</b> is not given than z-coordinates are used for interpolation. Parameter <b>column</b> is required when input is 2D vector layer.</p>
<p><i>v.surf.bspline</i> can produce raster (<b>raster_output</b>) OR vector <b>output</b> but NOT simultaneously. Note that topology is not built for output point vector layer. If required, the topology can be built using <i>v.build</i>.</p>
<p>If output is a point vector layer and <b>sparse</b> is not specified, the output vector layer will contain points at the same locations as observation points in the input layer but the values of the output points will be interpolated values. If a <b>sparse</b> point vector layer is specified, the output vector layer will contain points at the same locations as the sparse vector layer points. The values will be those of the interpolated raster surface at those points.</p>
<p>A cross validation &quot;leave-one-out&quot; analysis is available to help to determine the optimal <b>lambda_i</b> value that produces an interpolation that best fits the original observation data. The more points used for cross-validation, the longer the time needed for computation. Empirical testing indicates a threshold of a maximum of 100 points is recommended. Note that cross validation can run very slowly if more than 100 observations are used. The cross-validation output reports <i>mean</i> and <i>rms</i> of the residuals from the true point value and the estimated from the interpolation for a fixed series of <b>lambda_i</b> values. No vector nor raster output will be created when cross-validation is selected.</p> <h2>EXAMPLES</h2> <h3>Basic interpolation</h3>
<pre>v.surf.bspline input=point_vector output=interpolate_surface method=bicubic
</pre>
<p>A bicubic spline interpolation will be done and a point vector layer with estimated (i.e., interpolated) values will be created.</p> <h3>Basic interpolation and raster output with a longer spline step</h3>
<pre>v.surf.bspline input=point_vector raster=interpolate_surface ew_step=25 ns_step=25
</pre>
<p>A bilinear spline interpolation will be done with a spline step length of 25 map units. An interpolated raster layer will be created at the current region resolution.</p> <h3>Estimation of lambda_i parameter with a cross validation process</h3>
<pre>v.surf.bspline -c input=point_vector
</pre> <h3>Estimation on sparse points</h3>
<pre>v.surf.bspline input=point_vector sparse=sparse_points output=interpolate_surface
</pre>
<p>An output layer of vector points will be created, corresponding to the sparse vector layer, with interpolated values.</p> <h3>Using attribute values instead z-coordinates</h3>
<pre>v.surf.bspline input=point_vector raster=interpolate_surface layer=1 \
  column=attrib_column
</pre>
<p>The interpolation will be done using the values in <i>attrib_column</i>, in the table associated with layer 1.</p> <h3>North Carolina dataset example using z-coordinates for interpolation</h3>
<pre>g.region region=rural_1m res=2 -p
v.surf.bspline input=elev_lid792_bepts raster=elev_lid792_rast \
  ew_step=5 ns_step=5 method=bicubic lambda_i=0.1
</pre> <h2>KNOWN ISSUES</h2>
<p>In order to avoid RAM memory problems, an auxiliary table is needed for recording some intermediate calculations. This requires the <i>GROUP BY</i> SQL function is used. This function is not supported by the DBF driver. For this reason, vector output (<b>output</b>) is not permitted with the DBF driver. There are no problems with the raster map output from the DBF driver.</p> <h2>REFERENCES</h2> <ul> <li>Brovelli M. A., Cannata M., and Longoni U.M., 2004, LIDAR Data Filtering and DTM Interpolation Within GRASS, Transactions in GIS, April 2004, vol. 8, iss. 2, pp. 155-174(20), Blackwell Publishing Ltd</li> <li>Brovelli M. A. and Cannata M., 2004, Digital Terrain model reconstruction in urban areas from airborne laser scanning data: the method and an example for Pavia (Northern Italy). Computers and Geosciences 30, pp.325-331</li> <li>Brovelli M. A e Longoni U.M., 2003, Software per il filtraggio di dati LIDAR, Rivista dell’Agenzia del Territorio, n. 3-2003, pp. 11-22 (ISSN 1593-2192)</li> <li>Antolin R. and Brovelli M.A., 2007, LiDAR data Filtering with GRASS GIS for the Determination of Digital Terrain Models. Proceedings of Jornadas de SIG Libre, Girona, España. CD ISBN: 978-84-690-3886-9</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>v.surf.idw,</i> <i>v.surf.rst</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHORS</h2>
<p>Original version (s.bspline.reg) in GRASS 5.4: Maria Antonia Brovelli, Massimiliano Cannata, Ulisse Longoni, Mirko Reguzzoni <br/> Update for GRASS 6 and improvements: Roberto Antolin</p> <h2>SOURCE CODE</h2>
<p>Available at: v.surf.bspline source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
