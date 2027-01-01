---
title: "plstring3(3)"
name: "plstring3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plstring3/"
description: "plstring3 – Plot a glyph at the specified 3D points"
---

<p><b>plstring3</b> - Plot a glyph at the specified 3D points</p> <h2>SYNOPSIS</h2>
<pre><code>plstring3(n, x, y, z, string)</code></pre><h2>DESCRIPTION</h2>
<p>Plot a glyph at the specified 3D points. (Supersedes <b>plpoin3</b>(3plplot) because many[!] more glyphs are accessible with <b>plstring3</b>(3plplot).) Set up the call to this function similar to what is done for <b>plline3</b>(3plplot). The glyph is specified with a PLplot user string. Note that the user string is not actually limited to one glyph so it is possible (but not normally useful) to plot more than one glyph at the specified points with this function. As with <b>plmtex</b>(3plplot) and <b>plptex</b>(3plplot), the user string can contain FCI escapes to determine the font, UTF-8 code to determine the glyph or else PLplot escapes for Hershey or unicode text to determine the glyph.</p>
<p>Redacted form: <b>plstring3(x, y, z, string)</b></p>
<p>This function is used in example 18.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of points in the <i>x</i>, <i>y</i>, and <i>z</i> vectors.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of the points.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of the points.</dd> 
<dt><i>z</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the z coordinates of the points.</dd> 
<dt><i>string</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string containing the glyph(s) to be plotted at each of the <i>n</i> points. points.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
