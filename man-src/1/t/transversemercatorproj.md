---
title: "transversemercatorproj(1)"
name: "transversemercatorproj"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transversemercatorproj/"
description: "TransverseMercatorProj – perform transverse Mercator projection"
---

<p>TransverseMercatorProj -- perform transverse Mercator projection</p> <h2>SYNOPSIS</h2>
<pre><code>TransverseMercatorProj [ -s | -t ] [ -l lon0 ] [ -k k0 ] [ -r ] [ -e a f ] [ -w ] [ -p prec ] [ --comment-delimiter commentdelim ] [ --version | -h | --help ] [ --input-file infile | --input-string instring ] [ --line-separator linesep ] [ --output-file outfile ]</code></pre><h2>DESCRIPTION</h2>
<p>Perform the transverse Mercator projections. Convert geodetic coordinates to transverse Mercator coordinates. The central meridian is given by <i>lon0</i>. The longitude of origin is the equator. The scale on the central meridian is <i>k0</i>. By default an implementation of the exact transverse Mercator projection is used.</p>
<p>Geodetic coordinates are provided on standard input as a set of lines containing (blank separated) <i>latitude</i> and <i>longitude</i> (decimal degrees or degrees, minutes, seconds); for details on the allowed formats for latitude and longitude, see the &quot;GEOGRAPHIC COORDINATES&quot; section of <b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1). For each set of geodetic coordinates, the corresponding projected easting, <i>x</i>, and northing, <i>y</i>, (meters) are printed on standard output together with the meridian convergence <i>gamma</i> (degrees) and scale <i>k</i>. The meridian convergence is the bearing of grid north (the <i>y</i> axis) measured clockwise from true north.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>use the sixth-order Krueger series approximation to the transverse Mercator projection instead of the exact projection.</dd> 
<dt><b>-t</b></dt> 
<dd>use the exact algorithm with the &quot;EXTENDED DOMAIN&quot;.</dd> 
<dt><b>-l</b> <i>lon0</i></dt> 
<dd>specify the longitude of origin <i>lon0</i> (degrees, default 0).</dd> 
<dt><b>-k</b> <i>k0</i></dt> 
<dd>specify the scale <i>k0</i> on the central meridian (default 0.9996).</dd> 
<dt><b>-r</b></dt> 
<dd>perform the reverse projection. <i>x</i> and <i>y</i> are given on standard input and each line of standard output gives <i>latitude</i>, <i>longitude</i>, <i>gamma</i>, and <i>k</i>.</dd> 
<dt><b>-e</b> <i>a</i> <i>f</i></dt> 
<dd>specify the ellipsoid via the equatorial radius, <i>a</i> and the flattening, <i>f</i>. Setting <i>f</i> = 0 results in a sphere. Specify <i>f</i> &lt; 0 for a prolate ellipsoid. A simple fraction, e.g., 1/297, is allowed for <i>f</i>. By default, the WGS84 ellipsoid is used, <i>a</i> = 6378137 m, <i>f</i> = 1/298.257223563. If the exact algorithm is used, <i>f</i> must be positive.</dd> 
<dt><b>-w</b></dt> 
<dd>on input and output, longitude precedes latitude (except that on input this can be overridden by a hemisphere designator, <i>N</i>, <i>S</i>, <i>E</i>, <i>W</i>).</dd> 
<dt><b>-p</b> <i>prec</i></dt> 
<dd>set the output precision to <i>prec</i> (default 6). <i>prec</i> is the number of digits after the decimal point for lengths (in meters). For latitudes and longitudes (in degrees), the number of digits after the decimal point is <i>prec</i> + 5. For the convergence (in degrees) and scale, the number of digits after the decimal point is <i>prec</i> + 6.</dd> 
<dt><b>--comment-delimiter</b> <i>commentdelim</i></dt> 
<dd>set the comment delimiter to <i>commentdelim</i> (e.g., &quot;#&quot; or &quot;//&quot;). If set, the input lines will be scanned for this delimiter and, if found, the delimiter and the rest of the line will be removed prior to processing and subsequently appended to the output line (separated by a space).</dd> 
<dt><b>--version</b></dt> 
<dd>print version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>print usage and exit.</dd> 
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
</dl> <h2>EXTENDED DOMAIN</h2>
<p>The exact transverse Mercator projection has a <i>branch point</i> on the equator at longitudes (relative to <i>lon0</i>) of +/- (1 - <i>e</i>) 90 = 82.636..., where <i>e</i> is the eccentricity of the ellipsoid. The standard convention for handling this branch point is to map positive (negative) latitudes into positive (negative) northings <i>y</i>; i.e., a branch cut is placed on the equator. With the <i>extended</i> domain, the northern sheet of the projection is extended into the south hemisphere by pushing the branch cut south from the branch points. See the reference below for details.</p> <h2>EXAMPLES</h2>
<pre>   echo 0 90 | TransverseMercatorProj
   =&gt; 25953592.84 9997964.94 90 18.40
   echo 260e5 100e5 | TransverseMercatorProj -r
   =&gt; -0.02 90.00 90.01 18.48
</pre> <h2>ERRORS</h2>
<p>An illegal line of input will print an error message to standard output beginning with &quot;ERROR:&quot; and causes <b>TransverseMercatorProj</b> to return an exit code of 1. However, an error does not cause <b>TransverseMercatorProj</b> to terminate; following lines will be converted.</p> <h2>AUTHOR</h2>
<p><b>TransverseMercatorProj</b> was written by Charles Karney.</p> <h2>SEE ALSO</h2>
<p>The algorithms for the transverse Mercator projection are described in C. F. F. Karney, <i>Transverse Mercator with an accuracy of a few</i> <i>nanometers</i>, J. Geodesy <b>85</b>(8), 475-485 (Aug. 2011); DOI &lt;https://doi.org/10.1007/s00190-011-0445-3&gt;; preprint &lt;https://arxiv.org/abs/1002.1417&gt;. The explanation of the extended domain of the projection with the <b>-t</b> option is given in Section 5 of this paper.</p> <h2>HISTORY</h2>
<p><b>TransverseMercatorProj</b> was added to GeographicLib, &lt;https://geographiclib.sourceforge.io&gt;, in 2009-01. Prior to version 1.9 it was called TransverseMercatorTest (and its interface was slightly different).</p>
