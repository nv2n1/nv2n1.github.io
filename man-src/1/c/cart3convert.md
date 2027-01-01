---
title: "Cart3Convert(1)"
name: "cart3convert"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cart3convert/"
description: "Cart3Convert – convert geocentric coordinates for a triaxial ellipsoid"
---

<p>Cart3Convert -- convert geocentric coordinates for a triaxial ellipsoid</p> <h2>SYNOPSIS</h2>
<pre><code>Cart3Convert [ -E | -G | -P | -C | -GX | -PX | -CX ] [ -r ] [ -3 | -D ] [ -R nrand ] [ --seed s ] [ -t a b c | -e b e2 k2 kp2 ] [ -d | -: ] [ -w ] [ -p prec ] [ --comment-delimiter commentdelim ] [ --version | -h | --help ] [ --input-file infile | --input-string instring ] [ --line-separator linesep ] [ --output-file outfile ]</code></pre><h2>DESCRIPTION</h2>
<p>Convert coordinates for a triaxial ellipsoid to geocentric coordinates. Geocentric coordinates have the origin at the center of the earth, with the <i>X</i>, <i>Y</i>, and <i>Z</i> axes aligned with the major, median, and minor semiaxes, <i>a</i>, <i>b</i>, and <i>c</i>. By default, the conversion is to geocentric coordinates. Specifying <b>-r</b> causes the reverse conversion to be performed.</p>
<p>Seven latitude/longitude/heading coordinate systems are supported</p>
<dl> 
<dt>1.</dt> 
<dd>Ellipsoidal coordinates, <i>beta</i>, <i>omega</i>, and <i>alpha</i>, signified by <b>-E</b>n (the default)</dd> 
<dt>2.</dt> 
<dd>Geodetic coordinates, <i>phi</i>, <i>lambda</i>, and <i>zeta</i>, signified by <b>-G</b>.</dd> 
<dt>3.</dt> 
<dd>Parametric coordinates, <i>phi'</i>, <i>lambda'</i>, and <i>zeta</i>, signified by <b>-P</b>.</dd> 
<dt>4.</dt> 
<dd>Geocentric coordinates, <i>phi&quot;</i>, <i>lambda&quot;</i>, and <i>zeta</i>, signified by <b>-C</b>.</dd> 
<dt>5.</dt> 
<dd>Geodetic coordinates, <i>phi*</i>, <i>lambda*</i>, and <i>zeta*</i>, with the north pole lying on the <i>X</i> axis, signified by <b>-GX</b>.</dd> 
<dt>6.</dt> 
<dd>Parametric coordinates, <i>phi*'</i>, <i>lambda*'</i>, and <i>zeta*</i>, with the north pole lying on the <i>X</i> axis, signified by <b>-PX</b>.</dd> 
<dt>7.</dt> 
<dd>Geocentric coordinates, <i>phi*&quot;</i>, <i>lambda*&quot;</i>, and <i>zeta*</i>, with the north pole lying on the <i>X</i> axis, signified by <b>-CX</b>.</dd>
</dl>
<p>In general, only ellipsoidal coordinates are orthogonal. However for all coordinates, we define the heading as the direction measured clockwise from a line of constant longitude. <i>zeta</i> is the same for the geodetic, parametric, and geocentric coordinate systems.</p>
<p>Points away from the surface of the ellipsoid can be described by the orthogonal height <i>h</i> above from the ellipsoid and the position is given by <i>phi</i>, <i>lambda</i> (giving the closest point on the ellipsoid), and <i>h</i>. Alternatively, the confocal ellipsoid of minor radius <i>c</i> + <i>H</i> point can be found and the position of the point is then given by <i>beta</i>, <i>omega</i> for the confocal ellipsoid and <i>H</i>.</p>
<p>By default, coordinates are provided on standard input as a set of lines containing (blank separated) <i>latitude</i> and <i>longitude</i> (decimal degrees or degrees, minutes and seconds). The interpretation of the coordinates is governed by the <b>-E</b>, <b>-G</b>, <b>-P</b>, <b>-C</b> <b>-GX</b>, <b>-PX</b>, and <b>-CX</b> flags. For each set of coordinates, the corresponding cartesian coordinates <i>X</i>, <i>Y</i>, <i>Z</i> (meters) are printed on standard output. If <i>-r</i> is provided, the reserve operation is undertaken reading <i>X</i>, <i>Y</i>, <i>Z</i> (which are assumed to denote a point on the ellipsoid) on standard input and printing the <i>latitude</i> and <i>longitude</i>.</p>
<p>If the <b>-3</b> flag is given (this cannot be combined with <b>-D</b>), an arbitrary point in three-dimensional space is specified either with <i>beta</i> <i>omega</i> <i>H</i> or with <i>phi</i> <i>lambda</i> <i>h</i>.</p>
<p>If the <b>-D</b> flag is given (this cannot be combined with <b>-3</b>), the heading (direction) is included in the computation converting <i>beta</i> <i>omega</i> <i>alpha</i> or <i>phi</i> <i>lambda</i> <i>zeta</i> to <i>X</i>, <i>Y</i>, <i>Z</i> <i>Vx</i>, <i>Vy</i>, <i>Vz</i> where [<i>vx</i>, <i>vy</i>, <i>vz</i>] is a unit vector lying in the surface of the ellipsoid.</p>
<p>If the <b>-R</b> flag is given, do not read any input; instead output random cartesian points lying on the surface of the ellipsoid. If the <b>-r</b> flag is specified the cartesian points are converted into one of the triaxial coordinate systems.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-E</b></dt> 
<dd><i>latitude</i> and <i>longitude</i> is interpreted as ellipsoidal coordinates <i>beta</i> and <i>omega</i>. This is the default.</dd> 
<dt><b>-G</b> or <b>-GX</b></dt> 
<dd><i>latitude</i> and <i>longitude</i> is interpreted as geodetic coordinates <i>phi</i> and <i>lambda</i>. The <b>X</b> added to the flags means that the north pole lies on the <i>X</i> axis.</dd> 
<dt><b>-P</b> or <b>-PX</b></dt> 
<dd><i>latitude</i> and <i>longitude</i> is interpreted as parametric coordinates <i>phi'</i> and <i>lambda'</i>. The <b>X</b> added to the flags means that the north pole lies on the <i>X</i> axis.</dd> 
<dt><b>-C</b> or <b>-CX</b></dt> 
<dd><i>latitude</i> and <i>longitude</i> is interpreted as geocentric coordinates <i>phi&quot;</i> and <i>lambda&quot;</i>. The <b>X</b> added to the flags means that the north pole lies on the <i>X</i> axis.</dd> 
<dt><b>-r</b></dt> 
<dd>perform the reverse projection from <i>x</i>, <i>y</i>, <i>z</i> to <i>latitude</i>, <i>longitude</i>. Unless <b>-3</b> is given, it is assumed that the point lies on the surface of the ellipsoid.</dd> 
<dt><b>-3</b></dt> 
<dd>include the height <i>h</i> or <i>H</i> in the calculation. This cannot be combined with <b>-D</b>.</dd> 
<dt><b>-D</b></dt> 
<dd>include the direction <i>alpha</i> or <i>zeta</i> in the calculation. With the <b>-r</b> option, it is assumed that the vector [<i>vx</i>, <i>vy</i>, <i>vz</i>] is tangent to the surface of the ellipsoid. This cannot be combined with <b>-3</b>.</dd> 
<dt><b>-R</b> <i>nrand</i></dt> 
<dd>output <i>nrand</i> random points on the surface of the ellipsoid as cartesian coordinates. With <b>-D</b> add also a random cartesian direction tangent to the surface of the ellipsoid. In this mode, nothing is read from standard input. With the <b>-r</b> option the random points are converted into one of the triaxial coordinate systems (and the direction is converted to a heading if <b>-D</b> is given).</dd> 
<dt><b>--seed</b> <i>s</i></dt> 
<dd>set the random number seed to <i>s</i> when using <b>-R</b>. <i>s</i> = 0 (the default) causes a random seed to be used.</dd> 
<dt><b>-t</b> <i>a</i> <i>b</i> <i>c</i></dt> 
<dd>specify the ellipsoid via its major semiaxis <i>a</i>, median semiaxis <i>b</i>, and minor semixis <i>c</i>. By default, we have <i>a</i> = 6378172 m, <i>b</i> = 6378102 m, <i>c</i> = 6356752 m, an approximate triaxial model of the earth. (With this model <i>omg</i> = 0deg, corresponds to <i>lon</i> = -14.93deg.</dd> 
<dt><b>-e</b> <i>b</i> <i>e2</i> <i>k2</i> <i>kp2</i></dt> 
<dd>specify the ellipsoid via the median semiaxis, <i>b</i> and the shape parameters <i>e2</i> = (<i>a</i>^2 - <i>c</i>^2)/<i>b</i>^2, <i>k2</i> = (<i>b</i>^2 - <i>c</i>^2)/(<i>a</i>^2 - <i>c</i>^2), and <i>kp2</i> = (<i>a</i>^2 - <i>b</i>^2)/(<i>a</i>^2 - <i>c</i>^2). Simple fractions are allowed for <i>e2</i>, <i>k2</i>, and <i>kp2</i>. Internally, the supplied values of <i>k2</i> and <i>kp2</i> are normalized so that <i>k2</i> + <i>kp2</i> = 1.</dd> 
<dt><b>-d</b></dt> 
<dd>output angles as degrees, minutes, seconds instead of decimal degrees.</dd> 
<dt><b>-:</b></dt> 
<dd>like <b>-d</b>, except use : as a separator instead of the d, ', and &quot; delimiters.</dd> 
<dt><b>-w</b></dt> 
<dd>toggle the longitude first flag (it starts off); if the flag is on, then on input and output, longitude precedes latitude (except that, on input, this can be overridden by a hemisphere designator, <i>N</i>, <i>S</i>, <i>E</i>, <i>W</i>).</dd> 
<dt><b>-p</b> <i>prec</i></dt> 
<dd>set the output precision to <i>prec</i> (default 3). For distances, <i>prec</i> is the number of digits after the decimal point for ellipsoids which are approximately the same size as the Earth; for other ellipsoids the precision is adjusted to retain the same relative precision. For latitudes and longitudes (in degrees), the number of digits after the decimal point is <i>prec</i> + 5. For cartesian directions, the precision is <i>prec</i> + 7.</dd> 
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
<pre>   echo 1 2 3 | Cart3Convert -t 3 2 1 -3 -p 0 -r
   =&gt; 58.69140 75.11263 2.5860649
   echo 58.69140 75.11263 2.5860649 | Cart3Convert -t 3 2 1 -3 -p 0
   =&gt; 1.0000001 2.0000003 2.9999999
</pre> <h2>ERRORS</h2>
<p>An illegal line of input will print an error message to standard output beginning with &quot;ERROR:&quot; and causes <b>Cart3Convert</b> to return an exit code of 1. However, an error does not cause <b>Cart3Convert</b> to terminate; following lines will be converted.</p> <h2>AUTHOR</h2>
<p><b>Cart3Convert</b> was written by Charles Karney.</p> <h2>SEE ALSO</h2>
<p><b>Geod3Solve</b>(1).</p>
<p>The algorithms are described in Appendices A and B of C. F. F. Karney, <i>Jacobi's solution for geodesics on a triaxial ellipsoid</i>, Technical Report, SRI International, Nov. 2025, &lt;https://arxiv.org/abs/2511.01621&gt;.</p>
<p>The Wikipedia page, Geodesics on an ellipsoid, &lt;https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid&gt;.</p> <h2>HISTORY</h2>
<p><b>Cart3Convert</b> was added to GeographicLib, &lt;https://geographiclib.sourceforge.io&gt;, in version 2.6.</p>
