---
title: "plot3dcl(3)"
name: "plot3dcl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plot3dcl/"
description: "plot3dcl – Magnitude colored plot surface with contour for z[x][y] with y index limits"
---

<p><b>plot3dcl</b> - Magnitude colored plot surface with contour for z[x][y] with y index limits</p> <h2>SYNOPSIS</h2>
<pre><code>plot3dcl(x, y, z, nx, ny, opt, clevel, nlevel, indexxmin, indexxmax, indexymin, indexymax)</code></pre><h2>DESCRIPTION</h2>
<p>When the implementation is completed this variant of <b>plot3dc</b>(3plplot) (see that function's documentation for more details) should be suitable for the case where the area of the <i>x</i>, <i>y</i> coordinate grid where <i>z</i> is defined can be non-rectangular. The implementation is incomplete so the last 4 parameters of plot3dcl; <i>indexxmin</i>, <i>indexxmax</i>, <i>indexymin</i>, and <i>indexymax</i>; are currently ignored and the functionality is otherwise identical to that of <b>plot3dc</b>(3plplot).</p>
<p>Redacted form: General: <b>plot3dcl(x, y, z, opt, clevel, indexxmin, indexymin, indexymax) </b></p>

<p>This function is not used in any example.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates at which the function is evaluated.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates at which the function is evaluated.</dd> 
<dt><i>z</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A matrix containing function values to plot. Should have dimensions of <i>nx</i> by <i>ny</i>.</dd> 
<dt><i>nx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of <i>x</i> values at which the function is evaluated.</dd> 
<dt><i>ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of <i>y</i> values at which the function is evaluated.</dd> 
<dt><i>opt</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Determines the way in which the surface is represented. To specify more than one option just add the options, e.g. DRAW_LINEXY + MAG_COLOR <i>opt</i>=DRAW_LINEX : Lines are drawn showing <i>z</i> as a function of <i>x</i> for each value of <i>y</i>[j] . <i>opt</i>=DRAW_LINEY : Lines are drawn showing <i>z</i> as a function of <i>y</i> for each value of <i>x</i>[i] . <i>opt</i>=DRAW_LINEXY : Network of lines is drawn connecting points at which function is defined. <i>opt</i>=MAG_COLOR : Each line in the mesh is colored according to the z value being plotted. The color is used from the current cmap1. <i>opt</i>=BASE_CONT : A contour plot is drawn at the base XY plane using parameters <i>nlevel</i> and <i>clevel</i>. <i>opt</i>=DRAW_SIDES : draws a curtain between the base XY plane and the borders of the plotted function.  </dd> 
<dt><i>clevel</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the contour levels.</dd> 
<dt><i>nlevel</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of elements in the clevel vector.</dd> 
<dt><i>indexxmin</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The index value (which must be ≥ 0) that corresponds to the first <i>x</i> index where <i>z</i> is defined.</dd> 
<dt><i>indexxmax</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The index value (which must be ≤ <i>nx</i>) which corresponds (by convention) to one more than the last <i>x</i> index value where <i>z</i> is defined.</dd> 
<dt><i>indexymin</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>y</i> index values which all must be ≥ 0. These values are the first <i>y</i> index where <i>z</i> is defined for a particular <i>x</i> index in the range from <i>indexxmin</i> to <i>indexxmax - 1</i>. The dimension of <i>indexymin</i> is <i>indexxmax</i>.</dd> 
<dt><i>indexymax</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>y</i> index values which all must be ≤ <i>ny</i>. These values correspond (by convention) to one more than the last <i>y</i> index where <i>z</i> is defined for a particular <i>x</i> index in the range from <i>indexxmin</i> to <i>indexxmax - 1</i>. The dimension of <i>indexymax</i> is <i>indexxmax</i>.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
