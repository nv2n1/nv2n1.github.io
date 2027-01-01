---
title: "Conformal3Proj(1)"
name: "conformal3proj"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conformal3proj/"
description: "Conformal3Proj – conformal projections for a triaxial ellipsoid"
---

<p>Conformal3Proj -- conformal projections for a triaxial ellipsoid</p> <h2>SYNOPSIS</h2>
<pre><code>Conformal3Proj [ -r ] [ -t a b c | -e b e2 k2 kp2 ] [ -tx ax bx cx | -ex bx e2x k2x kp2x ] [ -d | -: ] [ -w ] [ -p prec ] [ --comment-delimiter commentdelim ] [ --version | -h | --help ] [ --input-file infile | --input-string instring ] [ --line-separator linesep ] [ --output-file outfile ]</code></pre><h2>DESCRIPTION</h2>
<p>Project points using the Jacobi conformal projection. By default, the coordinates of points on a triaxial ellipsoid are read from standard input as ellipsoidal latitude and longitude and the projected points are written to standard output as easting and northing. The scale of the projection is appended to the output. Specifying <b>-r</b> causes the reverse projection to be performed.</p>
<p>If either <b>-tx</b> or <b>-ex</b> is given, then this describes a target ellipsoid onto which the points are conformally mapped via the Jacobi projections to intermediate spheres. In this case, the meridian convergence and the scale are appended to the output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>perform the reverse projection.</dd> 
<dt><b>-t</b> <i>a</i> <i>b</i> <i>c</i></dt> 
<dd>specify the ellipsoid via its major semiaxis <i>a</i>, median semiaxis <i>b</i>, and minor semixis <i>c</i>. By default, we have <i>a</i> = 6378172 m, <i>b</i> = 6378102 m, <i>c</i> = 6356752 m, an approximate triaxial model of the earth. (With this model <i>omg</i> = 0deg, corresponds to <i>lon</i> = -14.93deg.</dd> 
<dt><b>-e</b> <i>b</i> <i>e2</i> <i>k2</i> <i>kp2</i></dt> 
<dd>specify the ellipsoid via the median semiaxis, <i>b</i> and the shape parameters <i>e2</i> = (<i>a</i>^2 - <i>c</i>^2)/<i>b</i>^2, <i>k2</i> = (<i>b</i>^2 - <i>c</i>^2)/(<i>a</i>^2 - <i>c</i>^2), and <i>kp2</i> = (<i>a</i>^2 - <i>b</i>^2)/(<i>a</i>^2 - <i>c</i>^2). Simple fractions are allowed for <i>e2</i>, <i>k2</i>, and <i>kp2</i>. Internally, the supplied values of <i>k2</i> and <i>kp2</i> are normalized so that <i>k2</i> + <i>kp2</i> = 1.</dd> 
<dt><b>-tx</b> <i>ax</i> <i>bx</i> <i>cx</i></dt> 
<dd>specify the target ellipsoid via its semiaxes.</dd> 
<dt><b>-ex</b> <i>bx</i> <i>e2x</i> <i>k2x</i> <i>kp2x</i></dt> 
<dd>specify the target ellipsoid via its median semiaxes and shape parameters.</dd> 
<dt><b>-d</b></dt> 
<dd>output angles as degrees, minutes, seconds instead of decimal degrees.</dd> 
<dt><b>-:</b></dt> 
<dd>like <b>-d</b>, except use : as a separator instead of the d, ', and &quot; delimiters.</dd> 
<dt><b>-w</b></dt> 
<dd>toggle the longitude first flag (it starts off); if the flag is on, then on input and output, longitude precedes latitude (except that, on input, this can be overridden by a hemisphere designator, <i>N</i>, <i>S</i>, <i>E</i>, <i>W</i>).</dd> 
<dt><b>-p</b> <i>prec</i></dt> 
<dd>set the output precision to <i>prec</i> (default 3). For distances, <i>prec</i> is the number of digits after the decimal point for ellipsoids which are approximately the same size as the Earth; for other ellipsoids the precision is adjusted to retain the same relative precision. For latitudes and longitudes (in degrees), the number of digits after the decimal point is <i>prec</i> + 5. For the scale, the precision is <i>prec</i> + 7.</dd> 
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
<pre>   echo 33.3 44.4 | Conformal3Proj
   -5077732.396 3922571.859 1.1970343759
   echo -5077732.396 3922571.859 | Conformal3Proj -r
   33.30000000 44.40000000 1.1970343759
</pre> <h2>ERRORS</h2>
<p>An illegal line of input will print an error message to standard output beginning with &quot;ERROR:&quot; and causes <b>Conformal3Proj</b> to return an exit code of 1. However, an error does not cause <b>Conformal3Proj</b> to terminate; following lines will be converted.</p> <h2>SEE ALSO</h2>
<p>Ellipsoidal coordinates are documented in Section 2 of C. F. F. Karney, <i>Jacobi's solution for geodesics on a triaxial ellipsoid</i>, Technical Report, SRI International, Nov. 2025, &lt;https://arxiv.org/abs/2511.nnnnn&gt;.</p>
<p>The Wikipedia page, Geodesics on an ellipsoid, &lt;https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid&gt;.</p> <h2>AUTHOR</h2>
<p><b>Conformal3Proj</b> was written by Charles Karney.</p> <h2>HISTORY</h2>
<p><b>Conformal3Proj</b> was added to GeographicLib, &lt;https://geographiclib.sourceforge.io&gt;, in version 2.6.</p>
