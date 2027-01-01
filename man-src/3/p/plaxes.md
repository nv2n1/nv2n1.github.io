---
title: "plaxes(3)"
name: "plaxes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plaxes/"
description: "plaxes – Draw a box with axes, etc. with arbitrary origin"
---

<p><b>plaxes</b> - Draw a box with axes, etc. with arbitrary origin</p> <h2>SYNOPSIS</h2>
<pre><code>plaxes(x0, y0, xopt, xtick, nxsub, yopt, ytick, nysub)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a box around the currently defined viewport with arbitrary world-coordinate origin specified by <i>x0</i> and <i>y0</i> and labels it with world coordinate values appropriate to the window. Thus <b>plaxes</b>(3plplot) should only be called after defining both viewport and window. The ascii character strings <i>xopt</i> and <i>yopt</i> specify how the box should be drawn as described below. If ticks and/or subticks are to be drawn for a particular axis, the tick intervals and number of subintervals may be specified explicitly, or they may be defaulted by setting the appropriate arguments to zero.</p>
<p>Redacted form: General: <b>plaxes(x0, y0, xopt, xtick, nxsub, yopt, ytick, nysub)</b></p>

<p>This function is not used in any examples.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>x0</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>World X coordinate of origin.</dd> 
<dt><i>y0</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>World Y coordinate of origin.</dd> 
<dt><i>xopt</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying options for the x axis. The string can include any combination of the following letters (upper or lower case) in any order: a: Draws axis, X-axis is horizontal line (y=0), and Y-axis is vertical line (x=0). b: Draws bottom (X) or left (Y) edge of frame. c: Draws top (X) or right (Y) edge of frame. d: Plot labels as date / time. Values are assumed to be seconds since the epoch (as used by gmtime). f: Always use fixed point numeric labels. g: Draws a grid at the major tick interval. h: Draws a grid at the minor tick interval. i: Inverts tick marks, so they are drawn outwards, rather than inwards. l: Labels axis logarithmically. This only affects the labels, not the data, and so it is necessary to compute the logarithms of data points before passing them to any of the drawing routines. m: Writes numeric labels at major tick intervals in the unconventional location (above box for X, right of box for Y). n: Writes numeric labels at major tick intervals in the conventional location (below box for X, left of box for Y). o: Use custom labelling function to generate axis label text. The custom labelling function can be defined with the <b>plslabelfunc</b>(3plplot) command. s: Enables subticks between major ticks, only valid if t is also specified. t: Draws major ticks. u: Exactly like &quot;b&quot; except don't draw edge line. w: Exactly like &quot;c&quot; except don't draw edge line. x: Exactly like &quot;t&quot; (including the side effect of the numerical labels for the major ticks) except exclude drawing the major and minor tick marks.  </dd> 
<dt><i>xtick</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>World coordinate interval between major ticks on the x axis. If it is set to zero, PLplot automatically generates a suitable tick interval.</dd> 
<dt><i>nxsub</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subintervals between major x axis ticks for minor ticks. If it is set to zero, PLplot automatically generates a suitable minor tick interval.</dd> 
<dt><i>yopt</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying options for the y axis. The string can include any combination of the letters defined above for <i>xopt</i>, and in addition may contain: v: Write numeric labels for the y axis parallel to the base of the graph, rather than parallel to the axis.  </dd> 
<dt><i>ytick</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>World coordinate interval between major ticks on the y axis. If it is set to zero, PLplot automatically generates a suitable tick interval.</dd> 
<dt><i>nysub</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subintervals between major y axis ticks for minor ticks. If it is set to zero, PLplot automatically generates a suitable minor tick interval.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
