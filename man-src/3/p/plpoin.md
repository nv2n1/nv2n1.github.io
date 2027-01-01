---
title: "plpoin(3)"
name: "plpoin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plpoin/"
description: "plpoin – Plot a glyph at the specified points"
---

<p><b>plpoin</b> - Plot a glyph at the specified points</p> <h2>SYNOPSIS</h2>
<pre><code>plpoin(n, x, y, code)</code></pre><h2>DESCRIPTION</h2>
<p>Plot a glyph at the specified points. (This function is largely superseded by <b>plstring</b>(3plplot) which gives access to many[!] more glyphs.) <i>code</i>=-1 means try to just draw a point. Right now it's just a move and a draw at the same place. Not ideal, since a sufficiently intelligent output device may optimize it away, or there may be faster ways of doing it. This is OK for now, though, and offers a 4X speedup over drawing a Hershey font &quot;point&quot; (which is actually diamond shaped and therefore takes 4 strokes to draw). If 0 &lt; code &lt; 32, then a useful (but small subset) of Hershey symbols is plotted. If 32 &lt;= code &lt;= 127 the corresponding printable ASCII character is plotted.</p>
<p>Redacted form: <b>plpoin(x, y, code)</b></p>
<p>This function is used in examples 1, 6, 14, and 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of points in the <i>x</i> and <i>y</i> vectors.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of points.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of points.</dd> 
<dt><i>code</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Hershey symbol code (in &quot;ascii-indexed&quot; form with -1 &lt;= code &lt;= 127) corresponding to a glyph to be plotted at each of the <i>n</i> points.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
