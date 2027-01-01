---
title: "plline3(3)"
name: "plline3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plline3/"
description: "plline3 – Draw a line in 3 space"
---

<p><b>plline3</b> - Draw a line in 3 space</p> <h2>SYNOPSIS</h2>
<pre><code>plline3(n, x, y, z)</code></pre><h2>DESCRIPTION</h2>
<p>Draws line in 3 space defined by <i>n</i> points in <i>x</i>, <i>y</i>, and <i>z</i>. You must first set up the viewport, the 2d viewing window (in world coordinates), and the 3d normalized coordinate box. See x18c.c for more info.</p>
<p>Redacted form: <b>plline3(x, y, z)</b></p>
<p>This function is used in example 18.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of points defining line.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of points.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of points.</dd> 
<dt><i>z</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the z coordinates of points.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
