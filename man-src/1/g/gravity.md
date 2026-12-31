---
title: "gravity(1)"
name: "gravity"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gravity/"
description: "Gravity – compute the earth's gravity field"
---

<p>Gravity -- compute the earth's gravity field</p> <h2>SYNOPSIS</h2>
<pre><code>Gravity [ -n name ] [ -d dir ] [ -N Nmax ] [ -M Mmax ] [ -G | -D | -A | -H ] [ -c lat h ] [ -w ] [ -p prec ] [ -v ] [ --comment-delimiter commentdelim ] [ --version | -h | --help ] [ --input-file infile | --input-string instring ] [ --line-separator linesep ] [ --output-file outfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Gravity</b> reads in positions on standard input and prints out the gravitational field on standard output.</p>
<p>The input line is of the form <i>lat</i> <i>lon</i> <i>h</i>. <i>lat</i> and <i>lon</i> are the latitude and longitude expressed as decimal degrees or degrees, minutes, and seconds; for details on the allowed formats for latitude and longitude, see the &quot;GEOGRAPHIC COORDINATES&quot; section of <b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1). <i>h</i> is the height above the ellipsoid in meters; this quantity is optional and defaults to 0. Alternatively, the gravity field can be computed at various points on a circle of latitude (constant <i>lat</i> and <i>h</i>) via the <b>-c</b> option; in this case only the longitude should be given on the input lines. The quantities printed out are governed by the <b>-G</b> (default), <b>-D</b>, <b>-A</b>, or <b>-H</b> options.</p>
<p>All the supported gravity models, except for grs80, use WGS84 as the reference ellipsoid <i>a</i> = 6378137 m, <i>f</i> = 1/298.257223563, <i>omega</i> = 7292115e-11 rad/s, and <i>GM</i> = 3986004.418e8 m^3/s^2.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b> <i>name</i></dt> 
<dd>use gravity field model <i>name</i> instead of the default &quot;egm96&quot;. See &quot;MODELS&quot;.</dd> 
<dt><b>-d</b> <i>dir</i></dt> 
<dd>read gravity models from <i>dir</i> instead of the default. See &quot;MODELS&quot;.</dd> 
<dt><b>-N</b> <i>Nmax</i></dt> 
<dd>limit the degree of the model to <i>Nmax</i>.</dd> 
<dt><b>-M</b> <i>Mmax</i></dt> 
<dd>limit the order of the model to <i>Mmax</i>.</dd> 
<dt><b>-G</b></dt> 
<dd>compute the acceleration due to gravity (including the centrifugal acceleration due the the earth's rotation) <b>g</b>. The output consists of <i>gx</i> <i>gy</i> <i>gz</i> (all in m/s^2), where the <i>x</i>, <i>y</i>, and <i>z</i> components are in easterly, northerly, and up directions, respectively. Usually <i>gz</i> is negative.</dd> 
<dt><b>-D</b></dt> 
<dd>compute the gravity disturbance <b>delta</b> = <b>g</b> - <b>gamma</b>, where <b>gamma</b> is the &quot;normal&quot; gravity due to the reference ellipsoid . The output consists of <i>deltax</i> <i>deltay</i> <i>deltaz</i> (all in mGal, 1 mGal = 10^-5 m/s^2), where the <i>x</i>, <i>y</i>, and <i>z</i> components are in easterly, northerly, and up directions, respectively. Note that <i>deltax</i> = <i>gx</i>, because <i>gammax</i> = 0.</dd> 
<dt><b>-A</b></dt> 
<dd>computes the gravitational anomaly. The output consists of 3 items <i>Dg01</i> <i>xi</i> <i>eta</i>, where <i>Dg01</i> is in mGal (1 mGal = 10^-5 m/s^2) and <i>xi</i> and <i>eta</i> are in arcseconds. The gravitational anomaly compares the gravitational field <b>g</b> at <i>P</i> with the normal gravity <b>gamma</b> at <i>Q</i> where the <i>P</i> is vertically above <i>Q</i> and the gravitational potential at <i>P</i> equals the normal potential at <i>Q</i>. <i>Dg01</i> gives the difference in the magnitudes of these two vectors and <i>xi</i> and <i>eta</i> give the difference in their directions (as northerly and easterly components). The calculation uses a spherical approximation to match the results of the NGA's synthesis programs.</dd> 
<dt><b>-H</b></dt> 
<dd>compute the height of the geoid above the reference ellipsoid (in meters). In this case, <i>h</i> should be zero. The results accurately match the results of the NGA's synthesis programs. <b><a href="/docs/linux/man/1-geoideval/">GeoidEval</a></b>(1) can compute geoid heights much more quickly by interpolating on a grid of precomputed results; however the results from <b><a href="/docs/linux/man/1-geoideval/">GeoidEval</a></b>(1) are only accurate to a few millimeters.</dd> 
<dt><b>-c</b> <i>lat</i> <i>h</i></dt> 
<dd>evaluate the field on a circle of latitude given by <i>lat</i> and <i>h</i> instead of reading these quantities from the input lines. In this case, <b>Gravity</b> can calculate the field considerably more quickly. If geoid heights are being computed (the <b>-H</b> option), then <i>h</i> must be zero.</dd> 
<dt><b>-w</b></dt> 
<dd>toggle the longitude first flag (it starts off); if the flag is on, then on input and output, longitude precedes latitude (except that, on input, this can be overridden by a hemisphere designator, <i>N</i>, <i>S</i>, <i>E</i>, <i>W</i>).</dd> 
<dt><b>-p</b> <i>prec</i></dt> 
<dd>set the output precision to <i>prec</i>. By default <i>prec</i> is 5 for acceleration due to gravity, 3 for the gravity disturbance and anomaly, and 4 for the geoid height.</dd> 
<dt><b>-v</b></dt> 
<dd>print information about the gravity model on standard error before processing the input.</dd> 
<dt><b>--comment-delimiter</b> <i>commentdelim</i></dt> 
<dd>set the comment delimiter to <i>commentdelim</i> (e.g., &quot;#&quot; or &quot;//&quot;). If set, the input lines will be scanned for this delimiter and, if found, the delimiter and the rest of the line will be removed prior to processing and subsequently appended to the output line (separated by a space).</dd> 
<dt><b>--version</b></dt> 
<dd>print version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>print usage, the default gravity path and name, and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>print full documentation and exit.</dd> 
<dt><b>--input-file</b> <i>infile</i></dt> 
<dd>read input from the file <i>infile</i> instead of from standard input; a file name of &quot;-&quot; stands for standard input.</dd> 
<dt><b>--input-string</b> <i>instring</i></dt> 
<dd>read input from the string <i>instring</i> instead of from standard input. All occurrences of the line separator character (default is a semicolon) in <i>instring</i> are converted to newlines before the reading begins.</dd> 
<dt><b>--line-separator</b> <i>linesep</i></dt> 
<dd>set the line separator character to <i>linesep</i>. By default this is a semicolon.</dd> 
<dt><b>--output-file</b> <i>outfile</i></dt> 
<dd>write output to the file <i>outfile</i> instead of to standard output; a file name of &quot;-&quot; stands for standard output.</dd>
</dl> <h2>MODELS</h2>
<p><b>Gravity</b> computes the gravity field using one of the following models</p>

<pre>    egm84, earth gravity model 1984.  See
      https://earth-info.nga.mil/index.php?dir=wgs84&amp;action=wgs84#tab_egm84
    egm96, earth gravity model 1996.  See
      https://earth-info.nga.mil/index.php?dir=wgs84&amp;action=wgs84#tab_egm96
    egm2008, earth gravity model 2008.  See
      https://earth-info.nga.mil/index.php?dir=wgs84&amp;action=wgs84#tab_egm2008
    wgs84, world geodetic system 1984.  This returns the normal
      gravity for the WGS84 ellipsoid.
    grs80, geodetic reference system 1980.  This returns the normal
      gravity for the GRS80 ellipsoid.
</pre>
<p>These models approximate the gravitation field above the surface of the earth. By default, the &quot;egm96&quot; gravity model is used. This may changed by setting the environment variable &quot;GEOGRAPHICLIB_GRAVITY_NAME&quot; or with the <b>-n</b> option.</p>
<p>The gravity models will be loaded from a directory specified at compile time. This may changed by setting the environment variables &quot;GEOGRAPHICLIB_GRAVITY_PATH&quot; or &quot;GEOGRAPHICLIB_DATA&quot;, or with the <b>-d</b> option. The <b>-h</b> option prints the default gravity path and name. Use the <b>-v</b> option to ascertain the full path name of the data file.</p>
<p>Instructions for downloading and installing gravity models are available at &lt;https://geographiclib.sourceforge.io/C++/doc/gravity.html#gravityinst&gt;.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GEOGRAPHICLIB_GRAVITY_NAME</b></dt> 
<dd>Override the compile-time default gravity name of &quot;egm96&quot;. The <b>-h</b> option reports the value of <b>GEOGRAPHICLIB_GRAVITY_NAME</b>, if defined, otherwise it reports the compile-time value. If the <b>-n</b> <i>name</i> option is used, then <i>name</i> takes precedence.</dd> 
<dt><b>GEOGRAPHICLIB_GRAVITY_PATH</b></dt> 
<dd>Override the compile-time default gravity path. This is typically &quot;/usr/local/share/GeographicLib/gravity&quot; on Unix-like systems and &quot;C:/ProgramData/GeographicLib/gravity&quot; on Windows systems. The <b>-h</b> option reports the value of <b>GEOGRAPHICLIB_GRAVITY_PATH</b>, if defined, otherwise it reports the compile-time value. If the <b>-d</b> <i>dir</i> option is used, then <i>dir</i> takes precedence.</dd> 
<dt><b>GEOGRAPHICLIB_DATA</b></dt> 
<dd>Another way of overriding the compile-time default gravity path. If it is set (and if <b>GEOGRAPHICLIB_GRAVITY_PATH</b> is not set), then $<b>GEOGRAPHICLIB_DATA</b>/gravity is used.</dd>
</dl> <h2>ERRORS</h2>
<p>An illegal line of input will print an error message to standard output beginning with &quot;ERROR:&quot; and causes <b>Gravity</b> to return an exit code of 1. However, an error does not cause <b>Gravity</b> to terminate; following lines will be converted.</p> <h2>EXAMPLES</h2>
<p>The gravity field from EGM2008 at the top of Mount Everest</p>

<pre>    echo 27:59:17N 86:55:32E 8820 | Gravity -n egm2008
    =&gt; -0.00001 0.00103 -9.76782
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1), <b><a href="/docs/linux/man/1-geoideval/">GeoidEval</a></b>(1), <b><a href="/docs/linux/man/8-geographiclib-get-gravity/">geographiclib-get-gravity</a></b>(8).</p> <h2>AUTHOR</h2>
<p><b>Gravity</b> was written by Charles Karney.</p> <h2>HISTORY</h2>
<p><b>Gravity</b> was added to GeographicLib, &lt;https://geographiclib.sourceforge.io&gt;, in version 1.16.</p>
