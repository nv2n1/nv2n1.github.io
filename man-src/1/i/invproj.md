---
title: "invproj(1)"
name: "invproj"
section: "1"
letter: "i"
url: "/docs/linux/man/1-invproj/"
description: "proj – Cartographic projection filter"
---

<p>proj – Cartographic projection filter</p> <h2>SYNOPSIS</h2>
<p>proj [-beEfiIlmorsStTvVwW] [args]] ([+opt[=arg] ...] | {crs}) file ...</p><p>invproj [-beEfiIlmorsStTvVwW] [args]] ([+opt[=arg] ...] | {crs}) file ...</p><h2>DESCRIPTION</h2>
<p>proj and invproj perform respective forward and inverse conversion of cartographic data to or from cartesian data with a wide range of selectable projection functions.</p>
<p>invproj may not be available on all platforms; in this case use <b>proj -I</b> instead.</p>
<p>The following control parameters can appear in any order</p> <dl> 
<dt><b>-b</b></dt> 
<dd>Special option for binary coordinate data input and output through standard input and standard output. Data is assumed to be in system type double floating point words. This option is to be used when proj is a child process and allows bypassing formatting operations.</dd>
</dl><dl> 
<dt><b>-d &lt;n&gt;</b></dt> 

</dl><p>Added in version 5.2.0: Specify the number of decimals to round to in the output.</p>
 <dl> 
<dt><b>-i</b></dt> 
<dd>Selects binary input only (see <b>-b</b>).</dd>
</dl><dl> 
<dt><b>-I</b></dt> 
<dd>Alternate method to specify inverse projection. Redundant when used with invproj.</dd>
</dl><dl> 
<dt><b>-o</b></dt> 
<dd>Selects binary output only (see <b>-b</b>).</dd>
</dl><dl> 
<dt><b>-t&lt;a&gt;</b></dt> 
<dd>Where <i>a</i> specifies a character employed as the first character to denote a control line to be passed through without processing. This option applicable to ASCII input only. (# is the default value).</dd>
</dl><dl> 
<dt><b>-e &lt;string&gt;</b></dt> 
<dd>Where <i>string</i> is an arbitrary string to be output if an error is detected during data transformations. The default value is a three character string: <b>*\t*</b>. Note that if the <b>-b</b>, <b>-i</b> or <b>-o</b> options are employed, an error is returned as HUGE_VAL value for both return values.</dd>
</dl><dl> 
<dt><b>-E</b></dt> 
<dd>Causes the input coordinates to be copied to the output line prior to printing the converted values.</dd>
</dl><dl> 
<dt><b>-l&lt;[=id]&gt;</b></dt> 
<dd>List projection identifiers that can be selected with <i>+proj</i>. <b>proj -l=id</b> gives expanded description of projection <i>id</i>, e.g. <b>proj -l=merc</b>.</dd>
</dl><dl> 
<dt><b>-lp</b></dt> 
<dd>List of all projection id that can be used with the <i>+proj</i> parameter. Equivalent to <b>proj -l</b>.</dd>
</dl><dl> 
<dt><b>-lP</b></dt> 
<dd>Expanded description of all projections that can be used with the <i>+proj</i> parameter.</dd>
</dl><dl> 
<dt><b>-le</b></dt> 
<dd>List of all ellipsoids that can be selected with the <i>+ellps</i> parameters.</dd>
</dl><dl> 
<dt><b>-lu</b></dt> 
<dd>List of all distance units that can be selected with the <i>+units</i> parameter.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>This options reverses the order of the expected input from longitude-latitude or x-y to latitude-longitude or y-x.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>This options reverses the order of the output from x-y or longitude-latitude to y-x or latitude-longitude.</dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>Causes estimation of meridional and parallel scale factors, area scale factor and angular distortion, and maximum and minimum scale factors to be listed between for each input point. For conformal projections meridional and parallel scales factors will be equal and angular distortion zero. Equal area projections will have an area factor of 1.</dd>
</dl><dl> 
<dt><b>-m &lt;mult&gt;</b></dt> 
<dd>The cartesian data may be scaled by the <i>mult</i> parameter. When processing data in a forward projection mode the cartesian output values are multiplied by <i>mult</i> otherwise the input cartesian values are divided by <i>mult</i> before inverse projection. If the first two characters of <i>mult</i> are 1/ or 1: then the reciprocal value of <i>mult</i> is employed.</dd>
</dl><dl> 
<dt><b>-f &lt;format&gt;</b></dt> 
<dd>Where <i>format</i> is a printf format string to control the form of the output values. For inverse projections, the output will be in degrees when this option is employed. The default format is <b>&quot;%.2f&quot;</b> for forward projection and DMS for inverse.</dd>
</dl><dl> 
<dt><b>-w&lt;n&gt;</b></dt> 
<dd>Where <i>n</i> is the number of significant fractional digits to employ for seconds output (when the option is not specified, <b>-w3</b> is assumed).</dd>
</dl><dl> 
<dt><b>-W&lt;n&gt;</b></dt> 
<dd>Where <i>n</i> is the number of significant fractional digits to employ for seconds output. When <b>-W</b> is employed the fields will be constant width with leading zeroes.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Causes a listing of cartographic control parameters tested for and used by the program to be printed prior to input data.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option causes an expanded annotated listing of the characteristics of the projected point. <b>-v</b> is implied with this option.</dd>
</dl><p>The <i>+opt</i> run-line arguments are associated with cartographic parameters. Additional projection control parameters may be contained in two auxiliary control files: the first is optionally referenced with the <i>+init=file:id</i> and the second is always processed after the name of the projection has been established from either the run-line or the contents of +init file. The environment parameter <b>PROJ_DATA</b> establishes the default directory for a file reference without an absolute path. This is also used for supporting files like datum shift files.</p>
<p>Added in version 9.3.0: <i>{crs}</i> is one of the possibilities accepted by :c:<b>proj_create()</b>, provided it expresses a projected CRS, like a WKT string, an object code (like &quot;EPSG:32632&quot;) a PROJJSON string, etc. The projection computed will be those of the map projection implied by the transformation from the base geographic CRS of the projected CRS to the projected CRS.</p>

<p>One or more files (processed in left to right order) specify the source of data to be converted. A <b>-</b> will specify the location of processing standard input. If no files are specified, the input is assumed to be from stdin. For ASCII input data the two data values must be in the first two white space separated fields and when both input and output are ASCII all trailing portions of the input line are appended to the output line.</p>
<p>Input geographic data (longitude and latitude) must be in DMS or decimal degrees format and input cartesian data must be in units consistent with the ellipsoid major axis or sphere radius units. Output geographic coordinates will be in DMS (if the <b>-w</b> switch is not employed) and precise to 0.001&quot; with trailing, zero-valued minute-second fields deleted.</p> <h2>EXAMPLE</h2>
<p>The following script</p> 
<pre>proj +proj=utm +zone=12 -r &lt;&lt;EOF
45d15'33.1&quot; 111.5W
45d15.551666667N -111d30
+45.25919444444 111d30'000w
EOF
</pre>
<p>will perform UTM zone 12 forward projection. The default +ellps=GRS80 is used as no +ellps was specified. The geographic values of this example are equivalent and meant as examples of various forms of DMS input. The x-y output data will appear as three lines of:</p> 
<pre>460770.43     5011865.86
</pre>
<p>This other example</p> 
<pre>proj EPSG:6421 -V &lt;&lt;EOF
-120 35.8
EOF
</pre>
<p>Will perform the projection of the coordinates in &quot;NAD83(2011) / California zone 4&quot; (<i>EPSG:6421</i>) into its geographic system, &quot;NAD83(2011)&quot;, showing the expanded annotated listing. The output will appear as:</p> 
<pre>#Lambert Conformal Conic
#   Conic, Sph&amp;Ell
#   lat_1= and lat_2= or lat_0, k_0=
# +proj=lcc +lat_0=35.3333333333333 +lon_0=-119 +lat_1=37.25 +lat_2=36
# +x_0=2000000 +y_0=500000 +ellps=GRS80
#Final Earth figure: ellipsoid
#  Major axis (a): 6378137.000
#  1/flattening: 298.257222
#  squared eccentricity: 0.006694380023
Longitude: 120dW [ -120 ]
Latitude:  35d48'N [ 35.8 ]
Easting (x):   1909606.87
Northing (y):  552253.58
Meridian scale (h) : 1.00004382  ( 0.004382 % error )
Parallel scale (k) : 1.00004382  ( 0.004382 % error )
Areal scale (s):     1.00008765  ( 0.008765 % error )
Angular distortion (w): 0.000
Meridian/Parallel angle: 90.00000
Convergence : -0d35'47.714&quot; [ -0.59658715 ]
Max-min (Tissot axis a-b) scale error: 1.00004 1.00004
</pre>
<h2>OTHER PROGRAMS</h2>
<p>The proj program is limited to converting between geographic and projected coordinates within one datum.</p>
<p>The cs2cs program operates similarly, but allows translation between any pair of definable coordinate reference systems, including support for datum translation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cs2cs/">cs2cs</a>(1)</b>, <b>cct(1)</b>, <b><a href="/docs/linux/man/1-geod/">geod</a>(1)</b>, <b>gie(1)</b>, <b>projinfo(1)</b>, <b>projsync(1)</b></p> <h2>BUGS</h2>
<p>A list of known bugs can be found at &lt;https://github.com/OSGeo/PROJ/issues&gt; where new bug reports can be submitted to.</p> <h2>HOME PAGE</h2>
<p>&lt;https://proj.org/&gt;</p> <h2>Author</h2>
<p>Gerald I. Evenden</p> <h2>Copyright</h2>
<p>1983-2026, PROJ contributors</p>
