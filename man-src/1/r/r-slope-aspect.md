---
title: "r.slope.aspect(1)"
name: "r-slope-aspect"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-slope-aspect/"
description: "r.slope.aspect – Generates raster maps of slope, aspect, curvatures and partial derivatives from an elevation raster map. Aspect is calculated counterclockwise from east."
---

<p><i></i><b>r.slope.aspect</b> - Generates raster maps of slope, aspect, curvatures and partial derivatives from an elevation raster map. <br/> Aspect is calculated counterclockwise from east.</p> <h2>KEYWORDS</h2>
<p>raster, terrain, aspect, slope, curvature, parallel</p> <h2>SYNOPSIS</h2>
<p>r.slope.aspect r.slope.aspect --help r.slope.aspect [-aen] elevation=name [slope=name] [aspect=name] [format=string] [precision=string] [pcurvature=name] [tcurvature=name] [dx=name] [dy=name] [dxx=name] [dyy=name] [dxy=name] [zscale=float] [min_slope=float] [nprocs=integer] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Do not align the current region to the raster elevation map</dd> 
<dt><b>-e</b></dt> 
<dd>Compute output at edges and near NULL values</dd> 
<dt><b>-n</b></dt> 
<dd>Create aspect as degrees clockwise from North (azimuth), with flat = -9999 <br/> Default: degrees counter-clockwise from East, with flat = 0</dd> 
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
<dt><b>elevation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input elevation raster map</dd> 
<dt><b>slope</b>=<i>name</i></dt> 
<dd>Name for output slope raster map</dd> 
<dt><b>aspect</b>=<i>name</i></dt> 
<dd>Name for output aspect raster map</dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Format for reporting the slope <br/> Options: <i>degrees, percent</i> <br/> Default: <i>degrees</i></dd> 
<dt><b>precision</b>=<i>string</i></dt> 
<dd>Type of output aspect and slope maps <br/> Storage type for resultant raster map <br/> Options: <i>CELL, FCELL, DCELL</i> <br/> Default: <i>FCELL</i> <br/> <b>CELL</b>: Integer <br/> <b>FCELL</b>: Single precision floating point <br/> <b>DCELL</b>: Double precision floating point</dd> 
<dt><b>pcurvature</b>=<i>name</i></dt> 
<dd>Name for output profile curvature raster map</dd> 
<dt><b>tcurvature</b>=<i>name</i></dt> 
<dd>Name for output tangential curvature raster map</dd> 
<dt><b>dx</b>=<i>name</i></dt> 
<dd>Name for output first order partial derivative dx (E-W slope) raster map</dd> 
<dt><b>dy</b>=<i>name</i></dt> 
<dd>Name for output first order partial derivative dy (N-S slope) raster map</dd> 
<dt><b>dxx</b>=<i>name</i></dt> 
<dd>Name for output second order partial derivative dxx raster map</dd> 
<dt><b>dyy</b>=<i>name</i></dt> 
<dd>Name for output second order partial derivative dyy raster map</dd> 
<dt><b>dxy</b>=<i>name</i></dt> 
<dd>Name for output second order partial derivative dxy raster map</dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Multiplicative factor to convert elevation units to horizontal units <br/> Default: <i>1.0</i></dd> 
<dt><b>min_slope</b>=<i>float</i></dt> 
<dd>Minimum slope value (in percent) for which aspect is computed <br/> Default: <i>0.0</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.slope.aspect</i> generates raster maps of slope, aspect, curvatures and first and second order partial derivatives from a raster map of true elevation values. The user must specify the input <b>elevation</b> raster map and at least one output raster maps. The user can also specify the <b>format</b> for slope (degrees, percent; default=degrees), and the <b>zscale</b>: multiplicative factor to convert elevation units to horizontal units; (default 1.0).</p>
<p>The <b>elevation</b> input raster map specified by the user must contain true elevation values, <i>not</i> rescaled or categorized data. If the elevation values are in other units than in the horizontal units, they must be converted to horizontal units using the parameter <b>zscale</b>. <i>In GRASS, vertical units are not assumed to be meters any more.</i> <i>For example, if both your vertical and horizontal units are feet,</i> <i>parameter </i><b>zscale</b> must not be used.</p>
<p>The <b>aspect</b> output raster map indicates the direction that slopes are facing counterclockwise from East: 90 degrees is North, 180 is West, 270 is South, 360 is East. Zero aspect indicates flat areas with zero slope. Category and color table files are also generated for the aspect raster map. <br/> Note: These values can be transformed to azimuth values (90 is East, 180 is South, 270 is West, 360 is North) using r.mapcalc: <br/>
</p>
<pre># convert angles from CCW from East to CW from North
# modulus (%) can not be used with floating point aspect values
r.mapcalc &quot;azimuth_aspect = if(ccw_aspect == 0, 0, \
                            if(ccw_aspect &lt; 90, 90 - ccw_aspect, \
                            450 - ccw_aspect)))&quot;
</pre><p>Alternatively, the <b>-n</b> flag can be used to produce aspect as degrees CW from North. Aspect for flat areas is then set to -9999 (default: 0). Note: The reason for using -9999 is to be compliant with <b>gdaldem</b> which uses -9999 by default as the nodata value.</p><p>The aspect for slope equal to zero (flat areas) is set to zero (-9999 with <b>-n</b> flag). Thus, most cells with a very small slope end up having category 0, 45, ..., 360 in <b>aspect</b> output. It is possible to reduce the bias in these directions by filtering out the aspect in areas where the terrain is almost flat. A option <b>min_slope</b> can be used to specify the minimum slope for which aspect is computed. For all cells with slope &lt; <b>min_slope</b>, both slope and aspect are set to zero.</p>
<p>The <b>slope</b> output raster map contains slope values, stated in degrees of inclination from the horizontal if <b>format</b>=degrees option (the default) is chosen, and in percent rise if <b>format</b>=percent option is chosen. Category and color table files are generated.</p>
<p>Profile and tangential curvatures are the curvatures in the direction of steepest slope and in the direction of the contour tangent respectively. The curvatures are expressed as 1/metres, e.g. a curvature of 0.05 corresponds to a radius of curvature of 20m. Convex form values are positive and concave form values are negative.</p>

<table> <tr> <td>Example DEM</td> <td> </td> <td></td> </tr> <tr> <td>Slope (degree) from example DEM</td> <td> </td> <td>Aspect (degree) from example DEM</td> </tr> <tr> <td>Tangential curvature (m-1) from example DEM</td> <td> </td> <td>Profile curvature (m-1) from example DEM</td> <td> </td> <td></td> </tr>
</table>
<p>For some applications, the user will wish to use a reclassified raster map of slope that groups slope values into ranges of slope. This can be done using <i>r.reclass</i>. An example of a useful reclassification is given below: <br/>
</p>
<pre>          category      range   category labels
                     (in degrees)    (in percent)
             1         0-  1             0-  2%
             2         2-  3             3-  5%
             3         4-  5             6- 10%
             4         6-  8            11- 15%
             5         9- 11            16- 20%
             6        12- 14            21- 25%
             7        15- 90            26% and higher
     The following color table works well with the above
     reclassification.
          category   red   green   blue
             0       179    179     179
             1         0    102       0
             2         0    153       0
             3       128    153       0
             4       204    179       0
             5       128     51      51
             6       255      0       0
             7         0      0       0
</pre> <h2>NOTES</h2>
<p>To ensure that the raster elevation map is not inappropriately resampled, the settings for the current region are modified slightly (for the execution of the program only): the resolution is set to match the resolution of the elevation raster map and the edges of the region (i.e. the north, south, east and west) are shifted, if necessary, to line up along edges of the nearest cells in the elevation map. If the user really wants the raster elevation map resampled to the current region resolution, the <b>-a</b> flag should be specified.</p>
<p>The current mask is ignored.</p>
<p>The algorithm used to determine slope and aspect uses a 3x3 neighborhood around each cell in the raster elevation map. Thus, slope and aspect are not determineed for cells adjacent to the edges and NULL cells in the elevation map layer. These cells are by default set to nodata in output raster maps. With the <b>-e</b> flag, output values are estimated for these cells, avoiding cropping along the edges.</p>
<p>Horn’s formula is used to find the first order derivatives in x and y directions.</p>
<p>Only when using integer elevation models, the aspect is biased in 0, 45, 90, 180, 225, 270, 315, and 360 directions; i.e., the distribution of aspect categories is very uneven, with peaks at 0, 45,..., 360 categories. When working with floating point elevation models, no such aspect bias occurs.</p> <h3>PERFORMANCE</h3>
<p>To enable parallel processing, the user can specify the number of threads to be used with the <b>nprocs</b> parameter (default 1). The <b>memory</b> parameter (default 300) can also be provided to determine the size of the buffer for computation. <br/> <i>Figure: Benchmark on the left shows execution time for different</i> <i>number of cells, benchmark on the right shows execution time</i> <i>for different memory size for 5000x5000 raster. See benchmark scripts in source code.</i> <i>(Intel Core i9-10940X CPU @ 3.30GHz x 28) </i></p>
<p>To reduce the memory requirements to minimum, set option <b>memory</b> to zero. To take advantage of the parallelization, GRASS needs to compiled with OpenMP enabled.</p> <h2>EXAMPLES</h2> <h3>Calculation of slope, aspect, profile and tangential curvature</h3>
<p>In this example a slope, aspect, profile and tangential curvature map are computed from an elevation raster map (North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=elevation
r.slope.aspect elevation=elevation slope=slope aspect=aspect pcurvature=pcurv tcurvature=tcurv
# set nice color tables for output raster maps
r.colors -n map=slope color=sepia
r.colors map=aspect color=aspectcolr
r.colors map=pcurv color=curvature
r.colors map=tcurv color=curvature
</pre>
<p>Figure: Slope, aspect, profile and tangential curvature raster map (North Carolina dataset)</p> <h3>Classification of major aspect directions in compass orientation</h3>
<p>In the following example (based on the North Carolina sample dataset) we first generate the standard aspect map (oriented CCW from East), then convert it to compass orientation, and finally classify four major aspect directions (N, E, S, W): <br/>
</p>
<pre>g.region raster=elevation -p
# generate integer aspect map with degrees CCW from East
r.slope.aspect elevation=elevation aspect=myaspect precision=CELL
# generate compass orientation and classify four major directions (N, E, S, W)
r.mapcalc &quot;aspect_4_directions = eval( \\
   compass=(450 - myaspect ) % 360, \\
     if(compass &gt;=0. &amp;&amp; compass &lt; 45., 1)  \\
   + if(compass &gt;=45. &amp;&amp; compass &lt; 135., 2) \\
   + if(compass &gt;=135. &amp;&amp; compass &lt; 225., 3) \\
   + if(compass &gt;=225. &amp;&amp; compass &lt; 315., 4) \\
   + if(compass &gt;=315., 1) \\
)&quot;
# assign text labels
r.category aspect_4_directions separator=comma rules=- &lt;&lt; EOF
1,north
2,east
3,south
4,west
EOF
# assign color table
r.colors aspect_4_directions rules=- &lt;&lt; EOF
1 253,184,99
2 178,171,210
3 230,97,1
4 94,60,153
EOF
</pre><p>Aspect map classified to four major compass directions (zoomed subset shown)</p> <h2>REFERENCES</h2> <ul> <li>Horn, B. K. P. (1981). <i>Hill Shading and the Reflectance Map</i>, Proceedings of the IEEE, 69(1):14-47.</li> <li>Mitasova, H. (1985). <i>Cartographic aspects of computer surface modeling. PhD thesis.</i> Slovak Technical University , Bratislava</li> <li>Hofierka, J., Mitasova, H., Neteler, M., 2009. <i>Geomorphometry in GRASS GIS.</i> In: Hengl, T. and Reuter, H.I. (Eds), <i>Geomorphometry: Concepts, Software, Applications. </i> Developments in Soil Science, vol. 33, Elsevier, 387-410 pp, doi:10.1016/S0166-2481(08)00017-2, https://www.geomorphometry.org</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mapcalc,</i> <i>r.neighbors,</i> <i>r.reclass,</i> <i>r.rescale</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory <br/> Olga Waupotitsch, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.slope.aspect source code (history)</p>
<p>Latest change: Monday Feb 09 18:47:00 2026 in commit: 8cec756bc3c21c1086ba7c09dfda94b6a0e82f04</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
