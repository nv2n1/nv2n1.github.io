---

title: "cs2cs(1)"
name: "cs2cs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cs2cs/"
description: "cs2cs – Cartographic coordinate system filter"
---

<p>cs2cs – Cartographic coordinate system filter</p> <h2>SYNOPSIS</h2>
<pre><code>cs2cs [-eEfIlrstvwW [args]]
[[--area &lt;name_or_code&gt;] | [--bbox &lt;west_long,south_lat,east_long,north_lat&gt;]]
[--authority &lt;name&gt;] [--3d]
[--accuracy &lt;accuracy&gt;] [--only-best[=yes|=no]] [--no-ballpark]
[--s_epoch {epoch}] [--t_epoch {epoch}]
([+opt[=arg] ...] [+to +opt[=arg] ...] | {source_crs} {target_crs})
file ...</code></pre><p>where {source_crs} or {target_crs} is one of the possibilities accepted by proj_create(), provided it expresses a CRS</p><ul> <li>a proj-string,</li> <li>a WKT string,</li> <li>an object code (like &quot;EPSG:4326&quot;, &quot;urn:ogc:def:crs:EPSG::4326&quot;, &quot;urn:ogc:def:coordinateOperation:EPSG::1671&quot;),</li> <li>an Object name. e.g &quot;WGS 84&quot;, &quot;WGS 84 / UTM zone 31N&quot;. In that case as uniqueness is not guaranteed, heuristics are applied to determine the appropriate best match.</li> <li>a CRS name and a coordinate epoch, separated with '@'. For example &quot;&lt;ITRF2014@2025.0&gt;&quot;. (<i>added in 9.2</i>)</li> <li>a OGC URN combining references for compound coordinate reference systems (e.g &quot;&lt;urn:ogc:def:crs,crs:EPSG::2393,crs:EPSG::5717&gt;&quot; or custom abbreviated syntax &quot;EPSG:2393+5717&quot;),</li> <li>a OGC URN combining references for references for projected or derived CRSs e.g. for Projected 3D CRS &quot;UTM zone 31N / WGS 84 (3D)&quot;: &quot;&lt;urn:ogc:def:crs,crs:EPSG::4979,cs:PROJ::ENh,coordinateOperation:EPSG::16031&gt;&quot; (<i>added in 6.2</i>)</li> <li>a OGC URN combining references for concatenated operations (e.g. &quot;&lt;urn:ogc:def:coordinateOperation,coordinateOperation:EPSG::3895,coordinateOperation:EPSG::1618&gt;&quot;)</li> <li>a PROJJSON string. The jsonschema is at &lt;https://proj.org/schemas/v0.4/projjson.schema.json&gt; (<i>added in 6.2</i>)</li> <li>a compound CRS made from two object names separated with &quot; + &quot;. e.g. &quot;WGS 84 + EGM96 height&quot; (<i>added in 7.1</i>)</li>
</ul><p>Added in version 6.0.0.</p><p>Note:</p><p>before 7.0.1, it was needed to add +to between {source_crs} and {target_crs} when adding a filename</p><h2>DESCRIPTION</h2>
<p>cs2cs performs transformation between the source and destination cartographic coordinate reference system on a set of input points. The coordinate reference system transformation can include translation between projected and geographic coordinates as well as the application of datum shifts.</p>
<p>The following control parameters can appear in any order:</p> <dl> 
<dt><b>-I</b></dt> 
<dd>Perform the inverse transformation, that is from target CRS to source CRS.</dd>
</dl><dl> 
<dt><b>-t&lt;a&gt;</b></dt> 
<dd>Where <i>a</i> specifies a character employed as the first character to denote a control line to be passed through without processing. This option applicable to ASCII input only. (# is the default value).</dd>
</dl><dl> 
<dt><b>-d &lt;n&gt;</b></dt> 
<dd>Added in version 5.2.0.  <p>Specify the number of decimals to round to in the output.</p> </dd>
</dl><dl> 
<dt><b>-e &lt;string&gt;</b></dt> 
<dd>Where <i>string</i> is an arbitrary string to be output if an error is detected during data transformations. The default value is a three character string: <b>*\t*</b>.</dd>
</dl><dl> 
<dt><b>-E</b></dt> 
<dd>Causes the input coordinates to be copied to the output line prior to printing the converted values.</dd>
</dl><dl> 
<dt><b>-l&lt;[=id]&gt;</b></dt> 
<dd>List projection identifiers that can be selected with <i>+proj</i>. <b>cs2cs -l=id</b> gives expanded description of projection <i>id</i>, e.g. <b>cs2cs -l=merc</b>.</dd>
</dl><dl> 
<dt><b>-lp</b></dt> 
<dd>List of all projection id that can be used with the <i>+proj</i> parameter. Equivalent to <b>cs2cs -l</b>.</dd>
</dl><dl> 
<dt><b>-lP</b></dt> 
<dd>Expanded description of all projections that can be used with the <i>+proj</i> parameter.</dd>
</dl><dl> 
<dt><b>-le</b></dt> 
<dd>List of all ellipsoids that can be selected with the <i>+ellps</i> parameters.</dd>
</dl><dl> 
<dt><b>-lm</b></dt> 
<dd>List of hard-coded prime meridians that can be selected with the <i>+pm</i> parameter. Note that this list is no longer updated, and some values may conflict with other sources.</dd>
</dl><dl> 
<dt><b>-lu</b></dt> 
<dd>List of all distance units that can be selected with the <i>+units</i> parameter.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>This options reverses the order of the first two expected inputs from that specified by the CRS to the opposite order. The third coordinate, typically height, remains third.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>This options reverses the order of the first two expected outputs from that specified by the CRS to the opposite order. The third coordinate, typically height, remains third.</dd>
</dl><dl> 
<dt><b>-f &lt;format&gt;</b></dt> 
<dd>Where <i>format</i> is a printf format string to control the form of the output values. For inverse projections, the output will be in degrees when this option is employed. If a format is specified for inverse projection the output data will be in decimal degrees. The default format is <b>&quot;%.2f&quot;</b> for forward projection and DMS for inverse.</dd>
</dl><dl> 
<dt><b>-w&lt;n&gt;</b></dt> 
<dd>Where <i>n</i> is the number of significant fractional digits to employ for seconds output (when the option is not specified, <b>-w3</b> is assumed).</dd>
</dl><dl> 
<dt><b>-W&lt;n&gt;</b></dt> 
<dd>Where <i>n</i> is the number of significant fractional digits to employ for seconds output. When <b>-W</b> is employed the fields will be constant width with leading zeroes. Valid range: -W0 through -W8.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Causes a listing of cartographic control parameters tested for and used by the program to be printed prior to input data.</dd>
</dl><dl> 
<dt><b>--area &lt;name_or_code&gt;</b></dt> 
<dd>Added in version 8.0.0.  <p>Specify an area of interest to restrict the results when researching coordinate operations between 2 CRS. The area of interest can be specified either as a name (e.g &quot;Denmark - onshore&quot;) or a AUTHORITY:CODE (EPSG:3237)</p> <p>This option is mutually exclusive with <b>--bbox</b>.</p> </dd>
</dl><dl> 
<dt><b>--bbox &lt;west_long,south_lat,east_long,north_lat&gt;</b></dt> 
<dd>Added in version 8.0.0.  <p>Specify an area of interest to restrict the results when researching coordinate operations between 2 CRS. The area of interest is specified as a bounding box with geographic coordinates, expressed in degrees in a unspecified geographic CRS. <i>west_long</i> and <i>east_long</i> should be in the [-180,180] range, and <i>south_lat</i> and <i>north_lat</i> in the [-90,90]. <i>west_long</i> is generally lower than <i>east_long</i>, except in the case where the area of interest crosses the antimeridian.</p> </dd>
</dl><dl> 
<dt><b>--only-best[=yes|=no]</b></dt> 
<dd>Added in version 9.2.0.  <p>Force <i>cs2cs</i> to only use the best transformation known by PROJ. <i>cs2cs</i> will return an error if a grid needed for the best transformation is missing.</p> <p>Best transformation should be understood as the most accurate transformation available among all relevant for the point to transform, and if all known grids required to perform such transformation were accessible (either locally or through network).</p> <p>Note that the default value for this option can be also set with the <b>PROJ_ONLY_BEST_DEFAULT</b> environment variable, or with the <b>only_best_default</b> setting of proj.ini (<b>--only-best</b> when specified overrides such default value).</p> </dd>
</dl><dl> 
<dt><b>--no-ballpark</b></dt> 
<dd>Added in version 8.0.0.  <p>Disallow any coordinate operation that is, or contains, a Ballpark transformation</p> </dd>
</dl><dl> 
<dt><b>--accuracy &lt;accuracy&gt;</b></dt> 
<dd>Added in version 8.0.0.  <p>Sets the minimum desired accuracy for candidate coordinate operations.</p> </dd>
</dl><dl> 
<dt><b>--authority &lt;name&gt;</b></dt> 
<dd>Added in version 8.0.0.  <p>This option can be used to restrict the authority of coordinate operations looked up in the database. When not specified, coordinate operations from any authority will be searched, with the restrictions set in the <b>authority_to_authority_preference</b> database table related to the authority of the source/target CRS themselves. If authority is set to <b>any</b>, then coordinate operations from any authority will be searched If authority is a non-empty string different of <b>any</b>, then coordinate operations will be searched only in that authority namespace (e.g <b>EPSG</b>).</p> <p>This option is mutually exclusive with <b>--bbox</b>.</p> </dd>
</dl><dl> 
<dt><b>--3d</b></dt> 
<dd>Added in version 9.1.  <p>&quot;Promote&quot; 2D CRS(s) to their 3D version, where the vertical axis is the ellipsoidal height in metres, using the ellipsoid of the base geodetic CRS. Depending on PROJ versions and the exact nature of the CRS involved, especially before PROJ 9.1, a mix of 2D and 3D CRS could lead to 2D or 3D transformations. Starting with PROJ 9.1, both CRS need to be 3D for vertical transformation to possibly happen.</p> </dd>
</dl><dl> 
<dt><b>--s_epoch</b></dt> 
<dd>Added in version 9.4.  <p>Epoch of coordinates in the source CRS, as decimal year. Only applies to a dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>--t_epoch</b></dt> 
<dd>Added in version 9.4.  <p>Epoch of coordinates in the target CRS, as decimal year. Only applies to a dynamic CRS.</p> </dd>
</dl><p>The <i>+opt</i> run-line arguments are associated with cartographic parameters.</p>
<p>The cs2cs program takes two coordinate reference system (CRS) definitions. These can be given in a variety of formats such as EPSG-codes, WKT-strings or legacy PROJ.4 CRS descriptions.</p>
<p>If there is no second CRS defined, a geographic CRS based on the datum and ellipsoid of the source CRS is assumed. Note that the source and destination CRS can both of same or different nature (geographic, projected, compound CRS), or one of each and may have the same or different datums.</p>
<p>When using a WKT definition or a AUTHORITY:CODE, the axis order of the CRS will be enforced. So for example if using EPSG:4326, the first value expected (or returned) will be a latitude.</p>
<p>Internally, cs2cs uses the <b>proj_create_crs_to_crs()</b> function to compute the appropriate coordinate operation, so implementation details of this function directly impact the results returned by the program.</p>
<p>The environment parameter <b>PROJ_DATA</b> establishes the directory for resource files (database, datum shift grids, etc.)</p>
<p>One or more files (processed in left to right order) specify the source of data to be transformed. A <b>-</b> will specify the location of processing standard input. If no files are specified, the input is assumed to be from stdin. For input data the two data values must be in the first two white space separated fields and when both input and output are ASCII all trailing portions of the input line are appended to the output line.</p>
<p>Input geographic data (longitude and latitude) must be in DMS or decimal degrees format and input cartesian data must be in units consistent with the ellipsoid major axis or sphere radius units. Output geographic coordinates will normally be in DMS format (use <b>-f %.12f</b> for decimal degrees with 12 decimal places), while projected (cartesian) coordinates will be in linear (meter, feet) units.</p> <h3>Use of remote grids</h3>
<p>Added in version 7.0.0.</p>

<p>If the <b>PROJ_NETWORK</b> environment variable is set to <b>ON</b>, cs2cs will attempt to use remote grids stored on CDN (Content Delivery Network) storage, when they are not available locally.</p>
<p>More details are available in the Network capabilities section.</p> <h2>EXAMPLES</h2> <h3>Using EPSG CRS codes</h3>
<p>Transforming from WGS 84 latitude/longitude (in that order) to UTM Zone 31N/WGS 84</p> 
<pre>cs2cs EPSG:4326 EPSG:32631 &lt;&lt;EOF
45N 2E
EOF
</pre>
<p>outputs</p> 
<pre>421184.70   4983436.77 0.00
</pre>
<h3>Using EPSG CRS names</h3>
<p>Transforming from WGS 84 latitude/longitude (in that order) with EGM96 height to UTM Zone 31N/WGS 84 with WGS84 ellipsoidal height</p> 
<pre>echo 45 2 0 | cs2cs &quot;WGS 84 + EGM96 height&quot; &quot;WGS 84 / UTM zone 31N&quot; --3d
</pre>
<p>outputs</p> 
<pre>421184.70   4983436.77 50.69
</pre>
<p><b>Note:</b></p> <p>To get those exact values, you have need to have the EGM96 grid installed locally or use networking capabilities mentioned above.</p><h3>Using PROJ strings</h3>
<p>The following script</p> 
<pre>cs2cs +proj=latlong +datum=NAD83 +to +proj=utm +zone=10 +datum=NAD27 -r &lt;&lt;EOF
45°15'33.1&quot; 111.5W
45d15.551666667N -111d30
+45.25919444444 111d30'000w
EOF
</pre>
<p>will transform the input NAD83 geographic coordinates into NAD27 coordinates in the UTM projection with zone 10 selected. The geographic values of this example are equivalent and meant as examples of various forms of DMS input. The x-y output data will appear as three lines of:</p> 
<pre>1402285.93  5076292.58 0.00
</pre>
<p>To get those exact values, you have need to have all current grids installed (in that instance the NADCON5 <b>us_noaa_nadcon5_nad27_nad83_1986_conus.tif</b> grid) locally or use networking capabilities mentioned above.</p>
<p>To make sure you will get the optimal result, you may add <b>--only-best</b>. Assuming the above mentioned grid is <i>not</i> available,</p> 
<pre>echo -111.5 45.25919444444 | cs2cs --only-best +proj=latlong +datum=NAD83 +to +proj=utm +zone=10 +datum=NAD27
</pre>
<p>would return:</p> 
<pre>Attempt to use coordinate operation axis order change (2D) + Inverse of NAD27 to NAD83 (7) + axis order change (2D) + UTM zone 10N failed. Grid us_noaa_nadcon5_nad27_nad83_1986_conus.tif is not available. Consult https://proj.org/resource_files.html for guidance.
*   * inf
</pre>
<p>Otherwise, if you don't have the grid available and you don't specify <b>--only-best</b>:</p> 
<pre>echo -111.5 45.25919444444 | cs2cs --only-best +proj=latlong +datum=NAD83 +to +proj=utm +zone=10 +datum=NAD27
</pre>
<p>would return:</p> 
<pre>1402224.57  5076275.42 0.00
</pre>
<p>which is the result when the NAD27 and NAD83 datums are dealt as identical, which is an approximation at a level of several tens of metres.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-proj/">proj</a>(1)</b>, <b>cct(1)</b>, <b><a href="/docs/linux/man/1-geod/">geod</a>(1)</b>, <b>gie(1)</b>, <b>projinfo(1)</b>, <b>projsync(1)</b></p> <h2>BUGS</h2>
<p>A list of known bugs can be found at &lt;https://github.com/OSGeo/PROJ/issues&gt; where new bug reports can be submitted to.</p> <h2>HOME PAGE</h2>
<p>&lt;https://proj.org/&gt;</p> <h2>Author</h2>
<p>Frank Warmerdam</p> <h2>Copyright</h2>
<p>1983-2026, PROJ contributors</p>
