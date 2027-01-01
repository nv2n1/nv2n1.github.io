---
title: "plenv0(3)"
name: "plenv0"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plenv0/"
description: "plenv0 – Same as plenv(3plplot) but if in multiplot mode does not advance the subpage, instead clears it"
---

<p><b>plenv0</b> - Same as <b>plenv</b>(3plplot) but if in multiplot mode does not advance the subpage, instead clears it</p> <h2>SYNOPSIS</h2>
<pre><code>plenv0(xmin, xmax, ymin, ymax, just, axis)</code></pre><h2>DESCRIPTION</h2>
<p>Sets up plotter environment for simple graphs by calling <b>pladv</b>(3plplot) and setting up viewport and window to sensible default values. <b>plenv0</b>(3plplot) leaves a standard margin (left-hand margin of eight character heights, and a margin around the other three sides of five character heights) around most graphs for axis labels and a title. When these defaults are not suitable, use the individual routines <b>plvpas</b>(3plplot), <b>plvpor</b>(3plplot), or <b>plvasp</b>(3plplot) for setting up the viewport, <b>plwind</b>(3plplot) for defining the window, and <b>plbox</b>(3plplot) for drawing the box.</p>
<p>Redacted form: <b>plenv0(xmin, xmax, ymin, ymax, just, axis)</b></p>
<p>This function is used in example 21.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Value of x at left-hand edge of window (in world coordinates).</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Value of x at right-hand edge of window (in world coordinates).</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Value of y at bottom edge of window (in world coordinates).</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Value of y at top edge of window (in world coordinates).</dd> 
<dt><i>just</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Controls how the axes will be scaled: -1: the scales will not be set, the user must set up the scale before calling <b>plenv0</b>(3plplot) using <b>plsvpa</b>(3plplot), <b>plvasp</b>(3plplot) or other. 0: the x and y axes are scaled independently to use as much of the screen as possible. 1: the scales of the x and y axes are made equal. 2: the axis of the x and y axes are made equal, and the plot box will be square.  </dd> 
<dt><i>axis</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Controls drawing of the box around the plot: -2: draw no box, no tick marks, no numeric tick labels, no axes. -1: draw box only. 0: draw box, ticks, and numeric tick labels. 1: also draw coordinate axes at x=0 and y=0. 2: also draw a grid at major tick positions in both coordinates. 3: also draw a grid at minor tick positions in both coordinates. 10: same as 0 except logarithmic x tick marks. (The x data have to be converted to logarithms separately.) 11: same as 1 except logarithmic x tick marks. (The x data have to be converted to logarithms separately.) 12: same as 2 except logarithmic x tick marks. (The x data have to be converted to logarithms separately.) 13: same as 3 except logarithmic x tick marks. (The x data have to be converted to logarithms separately.) 20: same as 0 except logarithmic y tick marks. (The y data have to be converted to logarithms separately.) 21: same as 1 except logarithmic y tick marks. (The y data have to be converted to logarithms separately.) 22: same as 2 except logarithmic y tick marks. (The y data have to be converted to logarithms separately.) 23: same as 3 except logarithmic y tick marks. (The y data have to be converted to logarithms separately.) 30: same as 0 except logarithmic x and y tick marks. (The x and y data have to be converted to logarithms separately.) 31: same as 1 except logarithmic x and y tick marks. (The x and y data have to be converted to logarithms separately.) 32: same as 2 except logarithmic x and y tick marks. (The x and y data have to be converted to logarithms separately.) 33: same as 3 except logarithmic x and y tick marks. (The x and y data have to be converted to logarithms separately.) 40: same as 0 except date / time x labels. 41: same as 1 except date / time x labels. 42: same as 2 except date / time x labels. 43: same as 3 except date / time x labels. 50: same as 0 except date / time y labels. 51: same as 1 except date / time y labels. 52: same as 2 except date / time y labels. 53: same as 3 except date / time y labels. 60: same as 0 except date / time x and y labels. 61: same as 1 except date / time x and y labels. 62: same as 2 except date / time x and y labels. 63: same as 3 except date / time x and y labels. 70: same as 0 except custom x and y labels. 71: same as 1 except custom x and y labels. 72: same as 2 except custom x and y labels. 73: same as 3 except custom x and y labels.   </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
