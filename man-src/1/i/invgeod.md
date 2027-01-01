---
title: "invgeod(1)"
name: "invgeod"
section: "1"
letter: "i"
url: "/docs/linux/man/1-invgeod/"
description: "geod – Geodesic computations"
---

<p>geod – Geodesic computations</p> <h2>SYNOPSIS</h2>
<p>geod +ellps=&lt;ellispoid&gt; [-afFIlptwW [args]] [+opt[=arg] ...] file ...</p><p>invgeod +ellps=&lt;ellispoid&gt; [-afFIlptwW [args]] [+opt[=arg] ...] file ...</p><h2>DESCRIPTION</h2>
<p>geod (direct) and invgeod (inverse) perform geodesic (Great Circle) computations for determining latitude, longitude and back azimuth of a terminus point given a initial point latitude, longitude, azimuth and distance (direct) or the forward and back azimuths and distance between an initial and terminus point latitudes and longitudes (inverse). The results are accurate to round off for |f| &lt; 1/50, where f is flattening.</p>
<p>invgeod may not be available on all platforms; in this case use <b>geod -I</b> instead.</p>
<p>The following command-line options can appear in any order:</p> <dl> 
<dt><b>-I</b></dt> 
<dd>Specifies that the inverse geodesic computation is to be performed. May be used with execution of geod as an alternative to invgeod execution.</dd>
</dl><dl> 
<dt><b>-a</b></dt> 
<dd>Latitude and longitudes of the initial and terminal points, forward and back azimuths and distance are output.</dd>
</dl><dl> 
<dt><b>-t&lt;a&gt;</b></dt> 
<dd>Where <i>a</i> specifies a character employed as the first character to denote a control line to be passed through without processing.</dd>
</dl><dl> 
<dt><b>-le</b></dt> 
<dd>Gives a listing of all the ellipsoids that may be selected with the <i>+ellps=</i> option.</dd>
</dl><dl> 
<dt><b>-lu</b></dt> 
<dd>Gives a listing of all the units that may be selected with the <i>+units=</i> option. (Default units are meters.)</dd>
</dl><dl> 
<dt><b>-f &lt;format&gt;</b></dt> 
<dd>Where <i>format</i> is a printf format string to control the output form of the geographic coordinate and azimuth values. The default mode is DMS.</dd>
</dl><dl> 
<dt><b>-F &lt;format&gt;</b></dt> 
<dd>Where <i>format</i> is a printf format string to control the output form of the distance value. The default mode is <b>&quot;%.3f&quot;</b>.</dd>
</dl><dl> 
<dt><b>-w&lt;n&gt;</b></dt> 
<dd>Where <i>n</i> is the number of significant fractional digits to employ for seconds output (when the option is not specified, <b>-w3</b> is assumed).</dd>
</dl><dl> 
<dt><b>-W&lt;n&gt;</b></dt> 
<dd>Where <i>n</i> is the number of significant fractional digits to employ for seconds output. When <b>-W</b> is employed the fields will be constant width with leading zeroes.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>This option causes the azimuthal values to be output as unsigned DMS numbers between 0 and 360 degrees. Also note <b>-f</b>.</dd>
</dl><p>The <i>+opt</i> command-line options are associated with geodetic parameters for specifying the ellipsoidal or sphere to use. controls. The options are processed in left to right order from the command line. Reentry of an option is ignored with the first occurrence assumed to be the desired value.</p>
<p>See the PROJ documentation for a full list of these parameters and controls.</p>
<p>One or more files (processed in left to right order) specify the source of data to be transformed. A <b>-</b> will specify the location of processing standard input. If no files are specified, the input is assumed to be from stdin.</p>
<p>For direct determinations input data must be in latitude, longitude, azimuth and distance order and output will be latitude, longitude and back azimuth of the terminus point. Latitude, longitude of the initial and terminus point are input for the inverse mode and respective forward and back azimuth from the initial and terminus points are output along with the distance between the points.</p>
<p>Input geographic coordinates (latitude and longitude) and azimuthal data must be in decimal degrees or DMS format and input distance data must be in units consistent with the ellipsoid major axis or sphere radius units. The latitude must lie in the range [-90d,90d]. Output geographic coordinates and azimuths will be in DMS (if the <b>-f</b> switch is not employed) to 0.001&quot; with trailing, zero-valued minute-second fields deleted. Output distance data will be in the same units as the ellipsoid or sphere radius.</p>
<p>The Earth's ellipsoidal figure may be selected in the same manner as program proj by using <i>+ellps=</i>, <i>+a=</i>, <i>+es=</i>, etc.</p>
<p>geod may also be used to determine intermediate points along either a geodesic line between two points or along an arc of specified distance from a geographic point. In both cases an initial point must be specified with <i>+lat_1=lat</i> and <i>+lon_1=long</i> parameters and either a terminus point <i>+lat_2=lat</i> and <i>+lon_2=long</i> or a distance and azimuth from the initial point with <i>+S=distance</i> and <i>+A=azimuth</i> must be specified.</p>
<p>If points along a geodesic are to be determined then either <i>+n_S=integer</i> specifying the number of intermediate points and/or <i>+del_S=distance</i> specifying the incremental distance between points must be specified.</p>
<p>To determine points along an arc equidistant from the initial point both <i>+del_A=angle</i> and <i>+n_A=integer</i> must be specified which determine the respective angular increments and number of points to be determined.</p> <h2>EXAMPLES</h2>
<p>The following script determines the geodesic azimuths and distance in U.S. statute miles from Boston, MA, to Portland, OR:</p> 
<pre>geod +ellps=clrk66 -I +units=us-mi &lt;&lt;EOF
42d15'N 71d07'W 45d31'N 123d41'W
EOF
</pre>
<p>which gives the results:</p> 
<pre>-66d31'50.141&quot; 75d39'13.083&quot; 2587.504
</pre>
<p>where the first two values are the azimuth from Boston to Portland, the back azimuth from Portland to Boston followed by the distance.</p>
<p>An example of forward geodesic use is to use the Boston location and determine Portland's location by azimuth and distance:</p> 
<pre>geod +ellps=clrk66 +units=us-mi &lt;&lt;EOF
42d15'N 71d07'W -66d31'50.141&quot; 2587.504
EOF
</pre>
<p>which gives:</p> 
<pre>45d31'0.003&quot;N 123d40'59.985&quot;W 75d39'13.094&quot;
</pre>
<p>i.e., the latitude and longitude of Portland, and the back azimuth from Portland to Boston.</p>
<p><b>Note:</b></p> <p>Lack of precision in the distance value compromises the precision of the Portland location.</p><h2>FURTHER READING</h2> <dl> 
<dt>1.</dt> 
<dd>GeographicLib &lt;https://geographiclib.sourceforge.io&gt;.</dd> 
<dt>2.</dt> 
<dd>C. F. F. Karney, Algorithms for Geodesics &lt;https://doi.org/10.1007/s00190-012-0578-z&gt;, J. Geodesy <b>87</b>(1), 43–55 (2013); addenda &lt;https://geographiclib.sourceforge.io/geod-addenda.html&gt;.</dd> 
<dt>3.</dt> 
<dd>A geodesic bibliography &lt;https://geographiclib.sourceforge.io/geodesic-papers/biblio.html&gt;.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-proj/">proj</a>(1)</b>, <b><a href="/docs/linux/man/1-cs2cs/">cs2cs</a>(1)</b>, <b>cct(1)</b>, <b>gie(1)</b>, <b>projinfo(1)</b>, <b>projsync(1)</b></p> <h2>BUGS</h2>
<p>A list of known bugs can be found at &lt;https://github.com/OSGeo/PROJ/issues&gt; where new bug reports can be submitted to.</p> <h2>HOME PAGE</h2>
<p>&lt;https://proj.org/&gt;</p> <h2>Author</h2>
<p>Charles Karney</p> <h2>Copyright</h2>
<p>1983-2026, PROJ contributors</p>
