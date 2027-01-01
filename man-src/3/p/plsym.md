---
title: "plsym(3)"
name: "plsym"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsym/"
description: "plsym – Plot a glyph at the specified points"
---

<p><b>plsym</b> - Plot a glyph at the specified points</p> <h2>SYNOPSIS</h2>
<pre><code>plsym(n, x, y, code)</code></pre><h2>DESCRIPTION</h2>
<p>Plot a glyph at the specified points. (This function is largely superseded by <b>plstring</b>(3plplot) which gives access to many[!] more glyphs.)</p>
<p>Redacted form: <b>plsym(x, y, code)</b></p>
<p>This function is used in example 7.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of points in the <i>x</i> and <i>y</i> vectors.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of the points.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of the points.</dd> 
<dt><i>code</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Hershey symbol code corresponding to a glyph to be plotted at each of the <i>n</i> points.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
