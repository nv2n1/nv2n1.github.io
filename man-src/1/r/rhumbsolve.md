---
title: "rhumbsolve(1)"
name: "rhumbsolve"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rhumbsolve/"
description: "RhumbSolve – perform rhumb line calculations"
---

<p>RhumbSolve -- perform rhumb line calculations</p> <h2>SYNOPSIS</h2>
<pre><code>RhumbSolve [ -i | -L lat1 lon1 azi12 ] [ -e a f ] [ -u ] [ -d | -: ] [ -w ] [ -p prec ] [ -E ] [ --comment-delimiter commentdelim ] [ --version | -h | --help ] [ --input-file infile | --input-string instring ] [ --line-separator linesep ] [ --output-file outfile ]</code></pre><h2>DESCRIPTION</h2>
<p>The path with constant heading between two points on the ellipsoid at (<i>lat1</i>, <i>lon1</i>) and (<i>lat2</i>, <i>lon2</i>) is called the rhumb line or loxodrome. Its length is <i>s12</i> and the rhumb line has a forward azimuth <i>azi12</i> along its length. The quantity <i>S12</i> is the area between the rhumb line from point 1 to point 2 and the equator; i.e., it is the area, measured counter-clockwise, of the geodesic quadrilateral with corners (<i>lat1</i>,<i>lon1</i>), (0,<i>lon1</i>), (0,<i>lon2</i>), and (<i>lat2</i>,<i>lon2</i>). The longitude becomes indeterminate when a rhumb line passes through a pole, and <b>RhumbSolve</b> reports NaNs for the longitude and the area in this case.</p>
<p><b>NOTE:</b> the rhumb line is <b>not</b> the shortest path between two points; that is the geodesic and it is calculated by <b><a href="/docs/linux/man/1-geodsolve/">GeodSolve</a></b>(1).</p>
<p><b>RhumbSolve</b> operates in one of three modes:</p>
<dl> 
<dt>1.</dt> 
<dd>By default, <b>RhumbSolve</b> accepts lines on the standard input containing <i>lat1</i> <i>lon1</i> <i>azi12</i> <i>s12</i> and prints <i>lat2</i> <i>lon2</i> <i>S12</i> on standard output. This is the direct calculation.</dd> 
<dt>2.</dt> 
<dd>With the <b>-i</b> option, <b>RhumbSolve</b> performs the inverse calculation. It reads lines containing <i>lat1</i> <i>lon1</i> <i>lat2</i> <i>lon2</i> and prints the values of <i>azi12</i> <i>s12</i> <i>S12</i> for the corresponding shortest rhumb lines.</dd> 
<dt>3.</dt> 
<dd>Command line arguments <b>-L</b> <i>lat1</i> <i>lon1</i> <i>azi12</i> specify a rhumb line. <b>RhumbSolve</b> then accepts a sequence of <i>s12</i> values (one per line) on standard input and prints <i>lat2</i> <i>lon2</i> <i>S12</i> for each. This generates a sequence of points on a rhumb line.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>perform an inverse calculation (see 2 above).</dd> 
<dt><b>-L</b> <i>lat1</i> <i>lon1</i> <i>azi12</i></dt> 
<dd>line mode (see 3 above); generate a sequence of points along the rhumb line specified by <i>lat1</i> <i>lon1</i> <i>azi12</i>. The <b>-w</b> flag can be used to swap the default order of the 2 geographic coordinates, provided that it appears before <b>-L</b>.</dd> 
<dt><b>-e</b> <i>a</i> <i>f</i></dt> 
<dd>specify the ellipsoid via the equatorial radius, <i>a</i> and the flattening, <i>f</i>. Setting <i>f</i> = 0 results in a sphere. Specify <i>f</i> &lt; 0 for a prolate ellipsoid. A simple fraction, e.g., 1/297, is allowed for <i>f</i>. By default, the WGS84 ellipsoid is used, <i>a</i> = 6378137 m, <i>f</i> = 1/298.257223563.</dd> 
<dt><b>-u</b></dt> 
<dd>unroll the longitude. Normally, on output longitudes are reduced to lie in [-180deg,180deg). However with this option, the returned longitude <i>lon2</i> is &quot;unrolled&quot; so that <i>lon2</i> - <i>lon1</i> indicates how often and in what sense the geodesic has encircled the earth.</dd> 
<dt><b>-d</b></dt> 
<dd>output angles as degrees, minutes, seconds instead of decimal degrees.</dd> 
<dt><b>-:</b></dt> 
<dd>like <b>-d</b>, except use : as a separator instead of the d, ', and &quot; delimiters.</dd> 
<dt><b>-w</b></dt> 
<dd>on input and output, longitude precedes latitude (except that on input this can be overridden by a hemisphere designator, <i>N</i>, <i>S</i>, <i>E</i>, <i>W</i>).</dd> 
<dt><b>-p</b> <i>prec</i></dt> 
<dd>set the output precision to <i>prec</i> (default 3); <i>prec</i> is the precision relative to 1 m. See &quot;PRECISION&quot;.</dd> 
<dt><b>-E</b></dt> 
<dd>By default, the rhumb line calculations are carried out using series expansions valid for |<i>f</i>| &lt; 0.01. If <b>-E</b> is supplied, exact equations for the rhumb line are used and the area integral is computed with an accurate fit based on this exact equations; these are valid for arbitrary eccentricities.</dd> 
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
</dl> <h2>INPUT</h2>
<p><b>RhumbSolve</b> measures all angles in degrees, all lengths (<i>s12</i>) in meters, and all areas (<i>S12</i>) in meters^2. On input angles (latitude, longitude, azimuth, arc length) can be as decimal degrees or degrees, minutes, seconds. For example, &quot;40d30&quot;, &quot;40d30'&quot;, &quot;40:30&quot;, &quot;40.5d&quot;, and 40.5 are all equivalent. By default, latitude precedes longitude for each point (the <b>-w</b> flag switches this convention); however on input either may be given first by appending (or prepending) <i>N</i> or <i>S</i> to the latitude and <i>E</i> or <i>W</i> to the longitude. Azimuths are measured clockwise from north; however this may be overridden with <i>E</i> or <i>W</i>.</p>
<p>For details on the allowed formats for angles, see the &quot;GEOGRAPHIC COORDINATES&quot; section of <b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1).</p> <h2>PRECISION</h2>
<p><i>prec</i> gives precision of the output with <i>prec</i> = 0 giving 1 m precision, <i>prec</i> = 3 giving 1 mm precision, etc. <i>prec</i> is the number of digits after the decimal point for lengths. For decimal degrees, the number of digits after the decimal point is <i>prec</i> + 5. For DMS (degree, minute, seconds) output, the number of digits after the decimal point in the seconds component is <i>prec</i> + 1. The minimum value of <i>prec</i> is 0 and the maximum is 10.</p> <h2>ERRORS</h2>
<p>An illegal line of input will print an error message to standard output beginning with &quot;ERROR:&quot; and causes <b>RhumbSolve</b> to return an exit code of 1. However, an error does not cause <b>RhumbSolve</b> to terminate; following lines will be converted.</p> <h2>ACCURACY</h2>
<p>The algorithm used by <b>RhumbSolve</b> uses either series expansions or (if <b>-E</b> is specified) exact formulas for computing the rhumb line and the area. These series are formulas are accurate for |<i>f</i>| &lt; 0.01 and the exact formulas apply for any value of the flattening. The computation of rhumb lines and the area involves the ratio of differences and, for nearly east- or west-going rhumb lines, this might result in a large loss of accuracy. However, this problem is avoided by the use of divided differences. For the WGS84 ellipsoid, the error is about 10 nanometers using either method.</p> <h2>EXAMPLES</h2>
<p>Route from JFK Airport to Singapore Changi Airport:</p>

<pre>   echo 40:38:23N 073:46:44W 01:21:33N 103:59:22E |
   RhumbSolve -i -: -p 0
   103:34:58.2 18523563 45921660958919
</pre>
<p>N.B. This is <b>not</b> the route typically taken by aircraft because it's considerably longer than the geodesic given by <b><a href="/docs/linux/man/1-geodsolve/">GeodSolve</a></b>(1).</p>
<p>Waypoints on the route at intervals of 2000km:</p>

<pre>   for ((i = 0; i &lt;= 20; i += 2)); do echo ${i}000000;done |
   RhumbSolve -L 40:38:23N 073:46:44W 103:34:58.2 -: -p 0
   40:38:23.0N 073:46:44.0W 0
   36:24:30.3N 051:28:26.4W 9817078307821
   32:10:26.8N 030:20:57.3W 18224745682005
   27:56:13.2N 010:10:54.2W 25358020327741
   23:41:50.1N 009:12:45.5E 31321269267102
   19:27:18.7N 027:59:22.1E 36195163180159
   15:12:40.2N 046:17:01.1E 40041499143669
   10:57:55.9N 064:12:52.8E 42906570007050
   06:43:07.3N 081:53:28.8E 44823504180200
   02:28:16.2N 099:24:54.5E 45813843358737
   01:46:36.0S 116:52:59.7E 45888525219677
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1), <b><a href="/docs/linux/man/1-geodsolve/">GeodSolve</a></b>(1).</p>
<p>An online version of this utility is available at &lt;https://geographiclib.sourceforge.io/cgi-bin/RhumbSolve&gt;.</p>
<p>An online version of this utility is available at &lt;https://geographiclib.sourceforge.io/cgi-bin/RhumbSolve&gt;.</p>
<p>This solution for rhumb line is described in C. F. F. Karney, <i>The area of rhumb polygons</i>, Stud. Geophys. Geod. 68(3--4), 99--120 (2024); DOI &lt;https://doi.org/10.1007/s11200-024-0709-z&gt;.</p>
<p>The Wikipedia page, Rhumb line, &lt;https://en.wikipedia.org/wiki/Rhumb_line&gt;.</p> <h2>AUTHOR</h2>
<p><b>RhumbSolve</b> was written by Charles Karney.</p> <h2>HISTORY</h2>
<p><b>RhumbSolve</b> was added to GeographicLib, &lt;https://geographiclib.sourceforge.io&gt;, in version 1.37 and substantially rewritten in version 2.2.</p>
