---
title: "xplot.org(1)"
name: "xplot-org"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xplot-org/"
description: "xplot.org – fast tool to graph and visualize lots of data"
---

<p><code>xplot.org</code> – fast tool to graph and visualize lots of data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xplot.org</code></td> <td>[<var>-v</var>] [<var>-x</var>] [<var>-y</var>] [<var>-tile</var>] [<var>-mono</var>] [<var>-1</var>] [<var>-d display</var> | <var>-display display</var>] [<var>-d2 display</var>] <var>file</var> [<var>files...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xplot.org</code> is a fast visualization tool for examining multiple data sets in parallel plots. It supports easy zoom-in and zoom-out capabilities, and synchronized views into multiple data sets (with the <var>-x</var>, <var>-y</var>, and <var>-tile</var> options).</p> <h2>OPTIONS</h2>
<ul> <li><var>-1</var> allows one to look at multiple data sets, one at a time. This changes the behavior of click-right and shift-click-right from exiting and printing to cycling forward and backward through the various plots.</li> <li><var>-d</var> <var>display,</var> <var>-display</var> <var>display,</var></li> <li><var>-d2</var> <var>display,</var> all select which display(s) on which to draw the graphs.</li> <li><var>-mono</var> causes the graph(s) to be drawn in black and white, with no use of color.</li> <li><var>-tile</var> allows one to look at multiple data sets in parallel. The plots will each consume 1/nth of the vertical space that would have been used with one plot. This works well if the window manager refrains from wasting pixels with decorative tabs and respects the hints that <code>xplot.org</code> provides.</li> <li><var>-v</var> prints the version number.</li> <li><var>-x</var> causes several graphs to be synchronized on the X-axis (zooming in one window zooms all the others, with the same portion of the X-axis on display). The Y-axis of the other graphs will be autoscaled to fit the data.</li> <li><var>-y</var> causes several graphs to be synchronized on the Y-axis (zooming in one window zooms all the others, with the same portion of the Y-axis on display).</li>
</ul> <h2>USE OF MOUSE BUTTONS</h2>
<p>When running <code>xplot.org,</code> the mouse may be used to zoom in and out on data.</p>
<p>Dragging with the left mouse button depressed while inside the axes of the graph draws a rubber-band box around the area to be replotted in the existing window.</p>
<p>Dragging with the left mouse button depressed while outside the axes (below the X-axis or to the left of the Y-axis) selects the range of the axis to plot. In effect, this is like the previous mechanism, but only zooming on one axis.</p>
<p>Dragging with the middle mouse button inside the axes pans the graph; the start-drag position ends up being at the end-drag position. Dragging on the axes pans only in one dimension.</p>
<p>Clicking the left mouse button zooms out to the previous view. One can zoom in multiple times, then back up through each view. Panning locations are not saved.</p>
<p>Clicking the right mouse button exits the program.</p>
<p>Shift-clicking on the mouse buttons produces Postscript files with the same axis extents as the current view. Shift-left produces a full-page view. Shift-middle produces a squarish plot, and shift-right a plot such that three of them fit on a page of LaTeX.</p> <h2>PLOT LANGUAGE</h2>
<p>There are several example files demo.0, demo.1, demo.2, etc., stored with the <code>xplot.org</code> sources. demo.0 lists all the commands.</p>
<p><code>xplot.org demo.0</code></p><p>demonstrates <code>xplot.org's</code> capabilities.</p><h2>USE WITH TCPDUMP</h2>
<p>The command</p>
<p><code>tcpdump -tt -S ... &gt; tcpdump.out</code></p><p>saves a <code>tcpdump</code> formatted output trace to <var>tcpdump.out. The</var> <var>-tt</var> and <var>-S</var> flags tell <code>tcpdump</code> to print an unformatted timestamp and to use absolute TCP sequence numbers.</p><p>This trace can then be examined by being processed with <code>tcpdump2xplot.</code></p>
<p><code>tcpdump -plot tcpdump.out</code></p> <h2>SEE ALSO</h2>
<p>tcpdump2xplot(1) <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>xplot.org</code> command was written by Tim Shepard as a tool to use in his analysis of TCP performance while at MIT. Some features were added by Andrew Heybey and Greg Troxel.</p> <h2>BUGS</h2>
<p>Some people may not like that the right mouse button exits without confirmation, although others consider it a feature that enables rapidly viewing hundreds of similar plots.</p>
<p>Should use standard X geometry specifications.</p>
