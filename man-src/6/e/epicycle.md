---
title: "epicycle(6)"
name: "epicycle"
section: "6"
letter: "e"
url: "/docs/linux/man/6-epicycle/"
description: "epicycle – draws a point moving around a circle which moves around a cicle which..."
---

<p>epicycle – draws a point moving around a circle which moves around a cicle which...</p> <h2>SYNOPSIS</h2>
<pre><code>epicycle [--display host:display.screen] [--root] [--window-id number][--window] [--mono] [--install] [--noinstall] [--visual viz] [--colors N] [--foreground name] [--color-shift N] [--delay microseconds] [--holdtime seconds] [--linewidth N] [--min_circles N] [--max_circles N] [--min_speed number] [--max_speed number] [--harmonics N] [--timestep number] [--divisor_poisson probability] [--size_factor_min number] [--size_factor_max number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The epicycle program draws the path traced out by a point on the edge of a circle. That circle rotates around a point on the rim of another circle, and so on, several times. The random curves produced can be simple or complex, convex or concave, but they are always closed curves (they never go in indefinitely).</p>
<p>You can configure both the way the curves are drawn and the way in which the random sequence of circles is generated, either with command-line options or X resources.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--display <i>host:display.screen</i></b></dt> 
<dd>Specifies which X display we should use (see the section DISPLAY NAMES in <b>X</b>(1) for more information about this option).</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display. If we're on a mono display, we have no choice.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--noinstall</b></dt> 
<dd>Don't install a private colormap for the window.</dd> 
<dt><b>--visual <i>viz</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual. Possible choices include  </dd>
</dl>
<p>default, best, mono, monochrome, gray, grey, color, staticgray, staticcolor, truecolor, grayscale, greyscale, pseudocolor, directcolor, <i>number</i></p><p>If a decimal or hexadecimal number is used, <b>XGetVisualInfo</b>(3X) is consulted to obtain the required visual.</p> <dl> 
<dt><b>--colors <i>N</i></b></dt> 
<dd>How many colors should be used (if possible). The colors are chosen randomly.</dd> 
<dt><b>--foreground <i>name</i></b></dt> 
<dd>With <b>--mono</b>, this option selects the foreground colour.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>Specifies the delay between drawing successive line segments of the path. If you do not specify <b>-sync</b>, some X servers may batch up several drawing operations together, producing a less smooth effect. This is more likely to happen in monochrome mode (on monochrome servers or when <b>--mono</b> is specified).</dd> 
<dt><b>--holdtime <i>seconds</i></b></dt> 
<dd>When the figure is complete, <i>epicycle</i> pauses this number of seconds.</dd> 
<dt><b>--linewidth <i>N</i></b></dt> 
<dd>Width in pixels of the body's track. Specifying values greater than one may cause slower drawing. The fastest value is usually zero, meaning one pixel.</dd> 
<dt><b>--min_circles <i>N</i></b></dt> 
<dd>Smallest number of epicycles in the figure.</dd> 
<dt><b>--max_circles <i>N</i></b></dt> 
<dd>Largest number of epicycles in the figure.</dd> 
<dt><b>--min_speed <i>number</i></b></dt> 
<dd>Smallest possible value for the base speed of revolution of the epicycles. The actual speeds of the epicycles vary from this down to <i>min_speed / harmonics</i><b>.</b></dd> 
<dt><b>--max_speed <i>number</i></b></dt> 
<dd>Smallest possible value for the base speed of revolution of the epicycles.</dd> 
<dt><b>--harmonics <i>N</i></b></dt> 
<dd>Number of possible harmonics; the larger this value is, the greater the possible variety of possible speeds of epicycle.</dd> 
<dt><b>--timestep <i>number</i></b></dt> 
<dd>Decreasing this value will reduce the distance the body moves for each line segment, possibly producing a smoother figure. Increasing it may produce faster results.</dd> 
<dt><b>--divisor_poisson <i>probability</i></b></dt> 
<dd>Each epicycle rotates at a rate which is a factor of the base speed. The speed of each epicycle is the base speed divided by some integer between 1 and the value of the <b>--harmonics</b> option. This integer is decided by starting at 1 and tossing a biased coin. For each consecutive head, the value is incremented by one. The integer will not be incremented above the value of the <b>--harmonics</b> option. The argument of this option decides the bias of the coin; it is the probability that that coin will produce a head at any given toss.</dd> 
<dt><b>--size_factor_min <i>number</i></b></dt> 
<dd>Epicycles are always at least this factor smaller than their parents.</dd> 
<dt><b>--size_factor_max <i>number</i></b></dt> 
<dd>Epicycles are never more than this factor smaller than their parents.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load. <b>--timestep</b> option multiplied by the timestepCoarseFactor resource. The default value of 1 will almost always work fast enough and so this resource is not available as a command-line option.</dd>
</dl> <h2>USER INTERFACE</h2>
<p>The program runs mostly without user interaction. When running on the root window, no input is accepted. When running in its own window, the program will exit if mouse button 3 is pressed. If any other mouse button is pressed, the current figure will be abandoned and another will be started.</p> <h2>HISTORY</h2>
<p>The geometry of epicycles was perfected by Hipparchus of Rhodes at some time around 125 B.C., 185 years after the birth of Aristarchus of Samos, the inventor of the heliocentric universe model. Hipparchus applied epicycles to the Sun and the Moon. Ptolemy of Alexandria went on to apply them to what was then the known universe, at around 150 A.D. Copernicus went on to apply them to the heliocentric model at the beginning of the sixteenth century. Johannes Kepler discovered that the planets actually move in elliptical orbits in about 1602. The inverse-square law of gravity was suggested by Boulliau in 1645. Isaac Newton's <i>Principia Mathematica</i> was published in 1687, and proved that Kepler's laws derived from Newtonian gravitation.</p> <h2>BUGS</h2>
<p>The colour selection is re-done for every figure. This may generate too much network traffic for this program to work well over slow or long links.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998, James Youngman. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>James Youngman &lt;jay@gnu.org&gt;, April 1998.</p>
