---
title: "plbox3(3)"
name: "plbox3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plbox3/"
description: "plbox3 – Draw a box with axes, etc, in 3-d"
---

<p><b>plbox3</b> - Draw a box with axes, etc, in 3-d</p> <h2>SYNOPSIS</h2>
<pre><code>plbox3(xopt, xlabel, xtick, nxsub, yopt, ylabel, ytick, nysub, zopt, zlabel, ztick, nzsub)</code></pre><h2>DESCRIPTION</h2>
<p>Draws axes, numeric and text labels for a three-dimensional surface plot. For a more complete description of three-dimensional plotting see the PLplot documentation.</p>
<p>Redacted form: General: <b>plbox3(xopt, xlabel, xtick, nxsub, yopt, ylabel, ytick, nysub, zopt, zlabel, ztick, nzsub)</b></p>

<p>This function is used in examples 8, 11, 18, and 21.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xopt</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying options for the x axis. The string can include any combination of the following letters (upper or lower case) in any order: b: Draws axis at base, at height z=<i>zmin</i> where <i>zmin</i> is defined by call to <b>plw3d</b>(3plplot). This character must be specified in order to use any of the other options. d: Plot labels as date / time. Values are assumed to be seconds since the epoch (as used by gmtime). f: Always use fixed point numeric labels. i: Inverts tick marks, so they are drawn downwards, rather than upwards. l: Labels axis logarithmically. This only affects the labels, not the data, and so it is necessary to compute the logarithms of data points before passing them to any of the drawing routines. n: Writes numeric labels at major tick intervals. o: Use custom labelling function to generate axis label text. The custom labelling function can be defined with the <b>plslabelfunc</b>(3plplot) command. s: Enables subticks between major ticks, only valid if t is also specified. t: Draws major ticks. u: If this is specified, the text label for the axis is written under the axis.  </dd> 
<dt><i>xlabel</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string specifying the text label for the x axis. It is only drawn if u is in the <i>xopt</i> string.</dd> 
<dt><i>xtick</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>World coordinate interval between major ticks on the x axis. If it is set to zero, PLplot automatically generates a suitable tick interval.</dd> 
<dt><i>nxsub</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subintervals between major x axis ticks for minor ticks. If it is set to zero, PLplot automatically generates a suitable minor tick interval.</dd> 
<dt><i>yopt</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying options for the y axis. The string is interpreted in the same way as <i>xopt</i>.</dd> 
<dt><i>ylabel</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string specifying the text label for the y axis. It is only drawn if u is in the <i>yopt</i> string.</dd> 
<dt><i>ytick</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>World coordinate interval between major ticks on the y axis. If it is set to zero, PLplot automatically generates a suitable tick interval.</dd> 
<dt><i>nysub</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subintervals between major y axis ticks for minor ticks. If it is set to zero, PLplot automatically generates a suitable minor tick interval.</dd> 
<dt><i>zopt</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying options for the z axis. The string can include any combination of the following letters (upper or lower case) in any order: b: Draws z axis to the left of the surface plot. c: Draws z axis to the right of the surface plot. d: Draws grid lines parallel to the x-y plane behind the figure. These lines are not drawn until after <b>plot3d</b>(3plplot) or <b>plmesh</b>(3plplot) are called because of the need for hidden line removal. e: Plot labels as date / time. Values are assumed to be seconds since the epoch (as used by gmtime). Note this suboption is interpreted the same as the d suboption for <i>xopt</i> and <i>yopt</i>, but it has to be identified as e for <i>zopt</i> since d has already been used for the different purpose above. f: Always use fixed point numeric labels. i: Inverts tick marks, so they are drawn away from the center. l: Labels axis logarithmically. This only affects the labels, not the data, and so it is necessary to compute the logarithms of data points before passing them to any of the drawing routines. m: Writes numeric labels at major tick intervals on the right-hand z axis. n: Writes numeric labels at major tick intervals on the left-hand z axis. o: Use custom labelling function to generate axis label text. The custom labelling function can be defined with the <b>plslabelfunc</b>(3plplot) command. s: Enables subticks between major ticks, only valid if t is also specified. t: Draws major ticks. u: If this is specified, the text label is written beside the left-hand axis. v: If this is specified, the text label is written beside the right-hand axis.  </dd> 
<dt><i>zlabel</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string specifying the text label for the z axis. It is only drawn if u or v are in the <i>zopt</i> string.</dd> 
<dt><i>ztick</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>World coordinate interval between major ticks on the z axis. If it is set to zero, PLplot automatically generates a suitable tick interval.</dd> 
<dt><i>nzsub</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subintervals between major z axis ticks for minor ticks. If it is set to zero, PLplot automatically generates a suitable minor tick interval.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
