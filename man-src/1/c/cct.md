---
title: "cct(1)"
name: "cct"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cct/"
description: "cct – Coordinate Conversion and Transformation"
---

<p>cct – Coordinate Conversion and Transformation</p> <h2>SYNOPSIS</h2>
<p>cct [-cIostvz [args]] +opt[=arg] ... file ...</p><p>or</p><p>cct [-cIostvz [args]] {object_definition} file ...</p><p>Where {object_definition} is one of the possibilities accepted by proj_create(), provided it expresses a coordinate operation</p><ul> <li>a proj-string,</li> <li>a WKT string,</li> <li>an object code (like &quot;EPSG:1671&quot; &quot;urn:ogc:def:coordinateOperation:EPSG::1671&quot;),</li> <li>an object name. e.g. &quot;ITRF2014 to ETRF2014 (1)&quot;. In that case as uniqueness is not guaranteed, heuristics are applied to determine the appropriate best match.</li> <li>a OGC URN combining references for concatenated operations (e.g. &quot;&lt;urn:ogc:def:coordinateOperation,coordinateOperation:EPSG::3895,coordinateOperation:EPSG::1618&gt;&quot;)</li> <li>a PROJJSON string. The jsonschema is at &lt;https://proj.org/schemas/v0.4/projjson.schema.json&gt;</li>
</ul><p>Added in version 8.0.0.</p><p>Note:</p><p>Before version 8.0.0 only proj-strings could be used to instantiate operations in cct.</p><p>or</p><p>cct [-cIostvz [args]] {object_reference} file ...</p><p>where {object_reference} is a filename preceded by the '@' character. The file referenced by the {object_reference} must contain a valid {object_definition}.</p><p>Added in version 8.0.0.</p><h2>DESCRIPTION</h2>
<p>cct is a 4D equivalent to the proj projection program, performs transformation coordinate systems on a set of input points. The coordinate system transformation can include translation between projected and geographic coordinates as well as the application of datum shifts.</p>
<p>Note however that unlike the proj, angular input must be in decimal degrees. Any minutes and seconds given will be silently dropped.</p>
<p>The following control parameters can appear in any order:</p> <dl> 
<dt><b>-c &lt;x,y,z,t&gt;</b></dt> 
<dd>Specify input columns for (up to) 4 input parameters. Defaults to 1,2,3,4.</dd>
</dl><dl> 
<dt><b>-d &lt;n&gt;</b></dt> 
<dd>Added in version 5.2.0.  <p>Specify the number of decimals to round to in the output.</p> </dd>
</dl><dl> 
<dt><b>-I</b></dt> 
<dd>Do the inverse transformation.</dd>
</dl><dl> 
<dt><b>-o &lt;output file name&gt;, --output=&lt;output file name&gt;</b></dt> 
<dd>Specify the name of the output file.</dd>
</dl><dl> 
<dt><b>-t &lt;time&gt;, --time=&lt;time&gt;</b></dt> 
<dd>Specify a fixed observation <i>time</i> to be used for all input data.</dd>
</dl><dl> 
<dt><b>-z &lt;height&gt;, --height=&lt;height&gt;</b></dt> 
<dd>Specify a fixed observation <i>height</i> to be used for all input data.</dd>
</dl><dl> 
<dt><b>-s &lt;n&gt;, --skip-lines=&lt;n&gt;</b></dt> 
<dd>Added in version 5.1.0.  <p>Skip the first <i>n</i> lines of input. This applies to any kind of input, whether it comes from <b>STDIN</b>, a file or interactive user input.</p> </dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Write non-essential, but potentially useful, information to stderr. Repeat for additional information (<b>-vv</b>, <b>-vvv</b>, etc.)</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Print version number.</dd>
</dl><p>The <i>+opt</i> arguments are associated with coordinate operation parameters. Usage varies with operation.</p>
<p>cct is an acronym meaning <i>Coordinate Conversion and Transformation</i>.</p>
<p>The acronym refers to definitions given in the OGC 08-015r2/ISO-19111 standard &quot;Geographical Information -- Spatial Referencing by Coordinates&quot;, which defines two different classes of <i>coordinate operations</i>:</p>
<p><i>Coordinate Conversions</i>, which are coordinate operations where input and output datum are identical (e.g. conversion from geographical to cartesian coordinates) and</p>
<p><i>Coordinate Transformations</i>, which are coordinate operations where input and output datums differ (e.g. change of reference frame).</p> <h2>USE OF REMOTE GRIDS</h2>
<p>Added in version 7.0.0.</p>

<p>If the <b>PROJ_NETWORK</b> environment variable is set to <b>ON</b>, cct will attempt to use remote grids stored on CDN (Content Delivery Network) storage, when they are not available locally.</p>
<p>More details are available in the Network capabilities section.</p> <h2>EXAMPLES</h2> <dl> 
<dt>1.</dt> 
<dd>The operator specs describe the action to be performed by cct. So the following script</dd>
</dl>
<pre>echo 12 55 0 0 | cct +proj=utm +zone=32 +ellps=GRS80
</pre>
<p>will transform the input geographic coordinates into UTM zone 32 coordinates. Hence, the command</p> 
<pre>echo 12 55 | cct -z0 -t0 +proj=utm +zone=32 +ellps=GRS80
</pre>
<p>Should give results comparable to the classic proj command</p> 
<pre>echo 12 55 | proj +proj=utm +zone=32 +ellps=GRS80
</pre>
<dl> 
<dt>2.</dt> 
<dd>Convert geographical input to UTM zone 32 on the GRS80 ellipsoid:</dd>
</dl>
<pre>cct +proj=utm +ellps=GRS80 +zone=32
</pre>
<dl> 
<dt>3.</dt> 
<dd>Roundtrip accuracy check for the case above:</dd>
</dl>
<pre>cct +proj=pipeline +ellps=GRS80 +zone=32 +step +proj=utm +step +proj=utm +inv
</pre>
<dl> 
<dt>4.</dt> 
<dd>As (2) but specify input columns for longitude, latitude, height and time:</dd>
</dl>
<pre>cct -c 5,2,1,4 +proj=utm +ellps=GRS80 +zone=32
</pre>
<dl> 
<dt>5.</dt> 
<dd>As (2) but specify fixed height and time, hence needing only 2 cols in input:</dd>
</dl>
<pre>cct -t 0 -z 0 +proj=utm +ellps=GRS80 +zone=32
</pre>
<dl> 
<dt>6.</dt> 
<dd>Auxiliary data following the coordinate input is forwarded to the output stream:</dd>
</dl>
<pre>$ echo 12 56 100 2018.0 auxiliary data | cct +proj=merc
1335833.8895   7522963.2411      100.0000     2018.0000 auxiliary data
</pre>
<dl> 
<dt>7.</dt> 
<dd>Coordinate operation referenced through its code</dd>
</dl>
<pre>$ echo 3541657.3778 948984.2343 5201383.5231 2020.5 | cct EPSG:8366
3541657.9112    948983.7503  5201383.2482     2020.5000
</pre>
<dl> 
<dt>8.</dt> 
<dd>Coordinate operation referenced through its name</dd>
</dl>
<pre>$ echo 3541657.3778 948984.2343 5201383.5231 2020.5 | cct &quot;ITRF2014 to ETRF2014 (1)&quot;
3541657.9112    948983.7503  5201383.2482     2020.5000
</pre>
<h2>BACKGROUND</h2>
<p>cct also refers to Carl Christian Tscherning (1942--2014), professor of Geodesy at the University of Copenhagen, mentor and advisor for a generation of Danish geodesists, colleague and collaborator for two generations of global geodesists, Secretary General for the International Association of Geodesy, IAG (1995--2007), fellow of the American Geophysical Union (1991), recipient of the IAG Levallois Medal (2007), the European Geosciences Union Vening Meinesz Medal (2008), and of numerous other honours.</p>
<p><i>cct</i>, or Christian, as he was known to most of us, was recognized for his good mood, his sharp wit, his tireless work, and his great commitment to the development of geodesy -- both through his scientific contributions, comprising more than 250 publications, and by his mentoring and teaching of the next generations of geodesists.</p>
<p>As Christian was an avid Fortran programmer, and a keen Unix connoisseur, he would have enjoyed to know that his initials would be used to name a modest Unix style transformation filter, hinting at the tireless aspect of his personality, which was certainly one of the reasons he accomplished so much, and meant so much to so many people.</p>
<p>Hence, in honour of <i>cct</i> (the geodesist) this is cct (the program).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-proj/">proj</a>(1)</b>, <b><a href="/docs/linux/man/1-cs2cs/">cs2cs</a>(1)</b>, <b><a href="/docs/linux/man/1-geod/">geod</a>(1)</b>, <b>gie(1)</b>, <b>projinfo(1)</b>, <b>projsync(1)</b></p> <h2>BUGS</h2>
<p>A list of known bugs can be found at &lt;https://github.com/OSGeo/PROJ/issues&gt; where new bug reports can be submitted to.</p> <h2>HOME PAGE</h2>
<p>&lt;https://proj.org/&gt;</p> <h2>Author</h2>
<p>Thomas Knudsen</p> <h2>Copyright</h2>
<p>1983-2026, PROJ contributors</p>
