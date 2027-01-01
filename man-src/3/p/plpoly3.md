---
title: "plpoly3(3)"
name: "plpoly3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plpoly3/"
description: "plpoly3 – Draw a polygon in 3 space"
---

<p><b>plpoly3</b> - Draw a polygon in 3 space</p> <h2>SYNOPSIS</h2>
<pre><code>plpoly3(n, x, y, z, draw, ifcc)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a polygon in 3 space defined by <i>n</i> points in <i>x</i>, <i>y</i>, and <i>z</i>. Setup like <b>plline3</b>(3plplot), but differs from that function in that <b>plpoly3</b>(3plplot) attempts to determine if the polygon is viewable depending on the order of the points within the vector and the value of <i>ifcc</i>. If the back of polygon is facing the viewer, then it isn't drawn. If this isn't what you want, then use <b>plline3</b>(3plplot) instead.</p>
<p>The points are assumed to be in a plane, and the directionality of the plane is determined from the first three points. Additional points do not have to lie on the plane defined by the first three, but if they do not, then the determination of visibility obviously can't be 100% accurate... So if you're 3 space polygons are too far from planar, consider breaking them into smaller polygons. 3 points define a plane :-).</p>
<p>Bugs: If one of the first two segments is of zero length, or if they are co-linear, the calculation of visibility has a 50/50 chance of being correct. Avoid such situations :-). See x18c.c for an example of this problem. (Search for 20.1).</p>
<p>Redacted form: <b>plpoly3(x, y, z, code)</b></p>
<p>This function is used in example 18.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of points defining line.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>n</i> x coordinates of points.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>n</i> y coordinates of points.</dd> 
<dt><i>z</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>n</i> z coordinates of points.</dd> 
<dt><i>draw</i> (<b>PLBOOL_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>n-1</i> Boolean values which control drawing the segments of the polygon. If <i>draw[i]</i> is true, then the polygon segment from index <i>[i]</i> to <i>[i+1]</i> is drawn, otherwise, not.</dd> 
<dt><i>ifcc</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>If <i>ifcc</i> is true the directionality of the polygon is determined by assuming the points are laid out in a counter-clockwise order. Otherwise, the directionality of the polygon is determined by assuming the points are laid out in a clockwise order.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
