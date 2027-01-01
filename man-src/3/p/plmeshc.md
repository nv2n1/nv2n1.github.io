---
title: "plmeshc(3)"
name: "plmeshc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plmeshc/"
description: "plmeshc – Magnitude colored plot surface mesh with contour"
---

<p><b>plmeshc</b> - Magnitude colored plot surface mesh with contour</p> <h2>SYNOPSIS</h2>
<pre><code>plmeshc(x, y, z, nx, ny, opt, clevel, nlevel)</code></pre><h2>DESCRIPTION</h2>
<p>A more powerful form of <b></b><b>plmesh</b><b>(3plplot)</b><b>: the surface mesh can be colored accordingly to the current z value being plotted, a contour plot can be drawn at the base XY plane, and a curtain can be drawn between the plotted function border and the base XY plane.</b></p>
<p>Redacted form: <b>plmeshc(x, y, z, opt, clevel)</b></p>
<p>This function is used in example 11.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates at which the function is evaluated.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates at which the function is evaluated.</dd> 
<dt><i>z</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A matrix containing function values to plot. Should have dimensions of <i>nx</i> by <i>ny</i>.</dd> 
<dt><i>nx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of <i>x</i> values at which function is evaluated.</dd> 
<dt><i>ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of <i>y</i> values at which function is evaluated.</dd> 
<dt><i>opt</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Determines the way in which the surface is represented. To specify more than one option just add the options, e.g. DRAW_LINEXY + MAG_COLOR <i>opt</i>=DRAW_LINEX : Lines are drawn showing <i>z</i> as a function of <i>x</i> for each value of <i>y</i>[j] . <i>opt</i>=DRAW_LINEY : Lines are drawn showing <i>z</i> as a function of <i>y</i> for each value of <i>x</i>[i] . <i>opt</i>=DRAW_LINEXY : Network of lines is drawn connecting points at which function is defined. <i>opt</i>=MAG_COLOR : Each line in the mesh is colored according to the z value being plotted. The color is used from the current cmap1. <i>opt</i>=BASE_CONT : A contour plot is drawn at the base XY plane using parameters <i>nlevel</i> and <i>clevel</i>. <i>opt</i>=DRAW_SIDES : draws a curtain between the base XY plane and the borders of the plotted function.  </dd> 
<dt><i>clevel</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the contour levels.</dd> 
<dt><i>nlevel</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of elements in the clevel vector.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
