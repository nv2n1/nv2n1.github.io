---
title: "plstring(3)"
name: "plstring"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plstring/"
description: "plstring – Plot a glyph at the specified points"
---

<p><b>plstring</b> - Plot a glyph at the specified points</p> <h2>SYNOPSIS</h2>
<pre><code>plstring(n, x, y, string)</code></pre><h2>DESCRIPTION</h2>
<p>Plot a glyph at the specified points. (Supersedes <b>plpoin</b>(3plplot) and <b>plsym</b>(3plplot) because many[!] more glyphs are accessible with <b>plstring</b>(3plplot).) The glyph is specified with a PLplot user string. Note that the user string is not actually limited to one glyph so it is possible (but not normally useful) to plot more than one glyph at the specified points with this function. As with <b>plmtex</b>(3plplot) and <b>plptex</b>(3plplot), the user string can contain FCI escapes to determine the font, UTF-8 code to determine the glyph or else PLplot escapes for Hershey or unicode text to determine the glyph.</p>
<p>Redacted form: <b>plstring(x, y, string)</b></p>
<p>This function is used in examples 4, 21 and 26.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of points in the <i>x</i> and <i>y</i> vectors.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of the points.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of the points.</dd> 
<dt><i>string</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string containing the glyph(s) to be plotted at each of the <i>n</i> points.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
