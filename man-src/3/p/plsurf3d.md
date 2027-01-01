---
title: "plsurf3d(3)"
name: "plsurf3d"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsurf3d/"
description: "plsurf3d – Plot shaded 3-d surface plot"
---

<p><b>plsurf3d</b> - Plot shaded 3-d surface plot</p> <h2>SYNOPSIS</h2>
<pre><code>plsurf3d(x, y, z, nx, ny, opt, clevel, nlevel)</code></pre><h2>DESCRIPTION</h2>
<p>Plots a three-dimensional shaded surface plot within the environment set up by <b>plw3d</b>(3plplot). The surface is defined by the two-dimensional matrix <i>z</i>[<i>nx</i>][<i>ny</i>], the point <i>z</i>[i][j] being the value of the function at (<i>x</i>[i],<i>y</i>[j]). Note that the points in vectors <i>x</i> and <i>y</i> do not need to be equally spaced, but must be stored in ascending order. For further details see the PLplot documentation.</p>
<p>Redacted form: <b>plsurf3d(x, y, z, opt, clevel)</b></p>
<p>This function is not used in any examples.</p> <h2>ARGUMENTS</h2>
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
<dd>Determines the way in which the surface is represented. To specify more than one option just add the options, e.g. FACETED + SURF_CONT <i>opt</i>=FACETED : Network of lines is drawn connecting points at which function is defined. <i>opt</i>=BASE_CONT : A contour plot is drawn at the base XY plane using parameters <i>nlevel</i> and <i>clevel</i>. <i>opt</i>=SURF_CONT : A contour plot is drawn at the surface plane using parameters <i>nlevel</i> and <i>clevel</i>. <i>opt</i>=DRAW_SIDES : draws a curtain between the base XY plane and the borders of the plotted function. <i>opt</i>=MAG_COLOR : the surface is colored according to the value of Z; if MAG_COLOR is not used, then the surface is colored according to the intensity of the reflected light in the surface from a light source whose position is set using <b>pllightsource</b>(3plplot).  </dd> 
<dt><i>clevel</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the contour levels.</dd> 
<dt><i>nlevel</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of elements in the clevel vector.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
