---
title: "conicproj(1)"
name: "conicproj"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conicproj/"
description: "ConicProj – perform conic projections"
---

<p>ConicProj -- perform conic projections</p> <h2>SYNOPSIS</h2>
<pre><code>ConicProj ( -c | -a ) lat1 lat2 [ -l lon0 ] [ -k k1 ] [ -r ] [ -e a f ] [ -w ] [ -p prec ] [ --comment-delimiter commentdelim ] [ --version | -h | --help ] [ --input-file infile | --input-string instring ] [ --line-separator linesep ] [ --output-file outfile ]</code></pre><h2>DESCRIPTION</h2>
<p>Perform one of two conic projections geodesics. Convert geodetic coordinates to either Lambert conformal conic or Albers equal area coordinates. The standard latitudes <i>lat1</i> and <i>lat2</i> are specified by that the <b>-c</b> option (for Lambert conformal conic) or the <b>-a</b> option (for Albers equal area). At least one of these options must be given (the last one given is used). Specify <i>lat1</i> = <i>lat2</i>, to obtain the case with a single standard parallel. The central meridian is given by <i>lon0</i>. The longitude of origin is given by the latitude of minimum (azimuthal) scale for Lambert conformal conic (Albers equal area). The (azimuthal) scale on the standard parallels is <i>k1</i>.</p>
<p>Geodetic coordinates are provided on standard input as a set of lines containing (blank separated) <i>latitude</i> and <i>longitude</i> (decimal degrees or degrees, minutes, seconds); for details on the allowed formats for latitude and longitude, see the &quot;GEOGRAPHIC COORDINATES&quot; section of <b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1). For each set of geodetic coordinates, the corresponding projected easting, <i>x</i>, and northing, <i>y</i>, (meters) are printed on standard output together with the meridian convergence <i>gamma</i> (degrees) and (azimuthal) scale <i>k</i>. For Albers equal area, the radial scale is 1/<i>k</i>. The meridian convergence is the bearing of the <i>y</i> axis measured clockwise from true north.</p>
<p>Special cases of the Lambert conformal projection are the Mercator projection (the standard latitudes equal and opposite) and the polar stereographic projection (both standard latitudes correspond to the same pole). Special cases of the Albers equal area projection are the cylindrical equal area projection (the standard latitudes equal and opposite), the Lambert azimuthal equal area projection (both standard latitude corresponds to the same pole), and the Lambert equal area conic projection (one standard parallel is at a pole).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>lat1</i> <i>lat2</i></dt> 
<dd>use the Lambert conformal conic projection with standard parallels <i>lat1</i> and <i>lat2</i>.</dd> 
<dt><b>-a</b> <i>lat1</i> <i>lat2</i></dt> 
<dd>use the Albers equal area projection with standard parallels <i>lat1</i> and <i>lat2</i>.</dd> 
<dt><b>-l</b> <i>lon0</i></dt> 
<dd>specify the longitude of origin <i>lon0</i> (degrees, default 0).</dd> 
<dt><b>-k</b> <i>k1</i></dt> 
<dd>specify the (azimuthal) scale <i>k1</i> on the standard parallels (default 1).</dd> 
<dt><b>-r</b></dt> 
<dd>perform the reverse projection. <i>x</i> and <i>y</i> are given on standard input and each line of standard output gives <i>latitude</i>, <i>longitude</i>, <i>gamma</i>, and <i>k</i>.</dd> 
<dt><b>-e</b> <i>a</i> <i>f</i></dt> 
<dd>specify the ellipsoid via the equatorial radius, <i>a</i> and the flattening, <i>f</i>. Setting <i>f</i> = 0 results in a sphere. Specify <i>f</i> &lt; 0 for a prolate ellipsoid. A simple fraction, e.g., 1/297, is allowed for <i>f</i>. By default, the WGS84 ellipsoid is used, <i>a</i> = 6378137 m, <i>f</i> = 1/298.257223563.</dd> 
<dt><b>-w</b></dt> 
<dd>toggle the longitude first flag (it starts off); if the flag is on, then on input and output, longitude precedes latitude (except that, on input, this can be overridden by a hemisphere designator, <i>N</i>, <i>S</i>, <i>E</i>, <i>W</i>).</dd> 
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
</dl> <h2>EXAMPLES</h2>
<pre>   echo 39.95N 75.17W | ConicProj -c 40d58 39d56 -l 77d45W
   =&gt; 220445 -52372 1.67 1.0
   echo 220445 -52372 | ConicProj -c 40d58 39d56 -l 77d45W -r
   =&gt; 39.95 -75.17 1.67 1.0
</pre> <h2>ERRORS</h2>
<p>An illegal line of input will print an error message to standard output beginning with &quot;ERROR:&quot; and causes <b>ConicProj</b> to return an exit code of 1. However, an error does not cause <b>ConicProj</b> to terminate; following lines will be converted.</p> <h2>AUTHOR</h2>
<p><b>ConicProj</b> was written by Charles Karney.</p> <h2>HISTORY</h2>
<p><b>ConicProj</b> was added to GeographicLib, &lt;https://geographiclib.sourceforge.io&gt;, in version 1.9.</p>
