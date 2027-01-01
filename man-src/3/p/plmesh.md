---
title: "plmesh(3)"
name: "plmesh"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plmesh/"
description: "plmesh – Plot surface mesh"
---

<p><b>plmesh</b> - Plot surface mesh</p> <h2>SYNOPSIS</h2>
<pre><code>plmesh(x, y, z, nx, ny, opt)</code></pre><h2>DESCRIPTION</h2>
<p>Plots a surface mesh within the environment set up by <b>plw3d</b>(3plplot). The surface is defined by the matrix <i>z</i>[<i>nx</i>][<i>ny</i>] , the point <i>z</i>[i][j] being the value of the function at (<i>x</i>[i], <i>y</i>[j]). Note that the points in vectors <i>x</i> and <i>y</i> do not need to be equally spaced, but must be stored in ascending order. The parameter <i>opt</i> controls the way in which the surface is displayed. For further details see the PLplot documentation.</p>
<p>Redacted form: <b>plmesh(x, y, z, opt)</b></p>
<p>This function is used in example 11.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates at which the function is evaluated.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates at which the function is evaluated.</dd> 
<dt><i>z</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A matrix containing function values to plot. Should have dimensions of <i>nx</i> by <i>ny</i>.</dd> 
<dt><i>nx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of <i>x</i> values at which function has been evaluated.</dd> 
<dt><i>ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of <i>y</i> values at which function has been evaluated.</dd> 
<dt><i>opt</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Determines the way in which the surface is represented: <i>opt</i>=DRAW_LINEX : Lines are drawn showing <i>z</i> as a function of <i>x</i> for each value of <i>y</i>[j] . <i>opt</i>=DRAW_LINEY : Lines are drawn showing <i>z</i> as a function of <i>y</i> for each value of <i>x</i>[i] . <i>opt</i>=DRAW_LINEXY : Network of lines is drawn connecting points at which function is defined.   </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
