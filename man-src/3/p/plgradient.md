---
title: "plgradient(3)"
name: "plgradient"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgradient/"
description: "plgradient – Draw linear gradient inside polygon"
---

<p><b>plgradient</b> - Draw linear gradient inside polygon</p> <h2>SYNOPSIS</h2>
<pre><code>plgradient(n, x, y, angle)</code></pre><h2>DESCRIPTION</h2>
<p>Draw a linear gradient using cmap1 inside the polygon defined by the <i>n</i> points (<i>x</i>[i], <i>y</i>[i]). Interpretation of the polygon is the same as for <b>plfill</b>(3plplot). The polygon coordinates and the gradient angle are all expressed in world coordinates. The angle from the <i>x</i> axis for both the rotated coordinate system and the gradient vector is specified by <i>angle</i>. The magnitude of the gradient vector is the difference between the maximum and minimum values of <i>x</i> for the vertices in the rotated coordinate system. The origin of the gradient vector can be interpreted as being anywhere on the line corresponding to the minimum <i>x</i> value for the vertices in the rotated coordinate system. The distance along the gradient vector is linearly transformed to the independent variable of color map 1 which ranges from 0. at the tail of the gradient vector to 1. at the head of the gradient vector. What is drawn is the RGBA color corresponding to the independent variable of cmap1. For more information about cmap1 (see the PLplot documentation).</p>
<p>Redacted form: <b>plgradient(x,y,angle)</b></p>
<p>This function is used in examples 25 and 30.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of vertices in polygon.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of vertices.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of vertices.</dd> 
<dt><i>angle</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Angle (degrees) of gradient vector from x axis.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
