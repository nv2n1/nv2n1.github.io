---
title: "attraction(6)"
name: "attraction"
section: "6"
letter: "a"
url: "/docs/linux/man/6-attraction/"
description: "attraction – interactions of opposing forces"
---

<p>attraction – interactions of opposing forces</p> <h2>SYNOPSIS</h2>
<pre><code>attraction [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--points int] [--threshold int] [--mode balls | lines | polygons | splines | filled-splines | tails ] [--size int] [--segments int] [--delay usecs] [--color-shift int] [--radius int] [--vx int] [--vy int] [--glow] [--noglow] [--orbit] [--viscosity float] [--walls] [--nowalls] [--maxspeed] [--nomaxspeed] [--correct-bounce] [--fast-bounce] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>attraction</i> program has several visually different modes of operation, all of which are based on the interactions of a set of control points which attract each other up to a certain distance, and then begin to repel each other. The attraction/repulsion is proportional to the distance between any two particles.</p> <h2>OPTIONS</h2>
<p><i>attraction</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--points integer</b></dt> 
<dd>How many control points should be used, or 0 to select the number randomly. Default 0. Between 3 and 15 works best.</dd> 
<dt><b>--threshold integer</b></dt> 
<dd>The distance (in pixels) from each particle at which the attractive force becomes repulsive. Default 100.</dd> 
<dt><b>--mode balls | lines | polygons | tails | splines | filled-splines</b></dt> 
<dd>In <i>balls</i> mode (the default) the control points are drawn as filled circles. The larger the circle, the more massive the particle. <p>In <i>lines</i> mode, the control points are connected by straight lines; the effect is something like <i>qix</i>.</p> <p>In <i>polygons</i> mode, the control points are connected by straight lines, and filled in. This is most interesting in color.</p> <p>In <i>splines</i> mode, a closed spline is interpolated from the control points.</p> <p>In <i>filled-splines</i> mode, the splines are filled in instead of being outlines. This is most interesting in color.</p> <p>In <i>tails</i> mode, the path which each particle follows is indicated by a worm-like trail, whose length is controlled by the <i>segments</i> parameter.</p> </dd> 
<dt><b>--size integer</b></dt> 
<dd>The size of the balls in pixels, or 0, meaning to select the sizes randomly (the default.) If this is specified, then all balls will be the same size. This option has an effect in all modes, since the ``size'' of the balls controls their mass.</dd> 
<dt><b>--segments integer</b></dt> 
<dd>If in <i>lines</i> or <i>polygons</i> mode, how many sets of line segments or polygons should be drawn. Default 500. This has no effect in <i>balls</i> mode. If <i>segments</i> is 0, then no segments will ever be erased (this is only useful in color.)</dd> 
<dt><b>--delay microseconds</b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 10000, or about 0.01 seconds.</dd> 
<dt><b>--color-shift int</b></dt> 
<dd>If on a color display, the color of the line segments or polygons will cycle through the color map. This specifies how many lines will be drawn before a new color is chosen. (When a small number of colors are available, increasing this value will yield smoother transitions.) Default 3. This has no effect in <i>balls</i> mode.</dd> 
<dt><b>--radius</b></dt> 
<dd>The size in pixels of the circle on which the points are initially positioned. The default is slightly smaller than the size of the window.</dd> 
<dt><b>--glow</b></dt> 
<dd>This is consulted only in <i>balls</i> mode. If this is specified, then the saturation of the colors of the points will vary according to their current acceleration. This has the effect that the balls flare brighter when they are reacting to each other most strongly. <p>In <i>glow</i> mode, all of the balls will be drawn the same (random) color, modulo the saturation shifts. In non-glow mode, the balls will each be drawn in a random color that doesn't change.</p> </dd> 
<dt><b>--noglow</b></dt> 
<dd>Don't do ``glowing.'' This is the default.</dd> 
<dt><b>--vx pixels</b></dt> 
 
<dt><b>--vy pixels</b></dt> 
<dd>Initial velocity of the balls. This has no effect in <b>--orbit</b> mode.</dd> 
<dt><b>--orbit</b></dt> 
<dd>Make the initial force on each ball be tangential to the circle on which they are initially placed, with the right velocity to hold them in orbit about each other. After a while, roundoff errors will cause the orbit to decay.</dd> 
<dt><b>--vmult float</b></dt> 
<dd>In orbit mode, the initial velocity of the balls is multiplied by this; a number less than 1 will make the balls pull closer together, and a larger number will make them move apart. The default is 0.9, meaning a slight inward pull.</dd> 
<dt><b>--viscosity float</b></dt> 
<dd>This sets the viscosity of the hypothetical fluid through which the control points move; the default is 1, meaning no resistance. Values higher than 1 aren't interesting; lower values cause less motion. <p>One interesting thing to try is</p> <pre>	attraction -viscosity 0.8 -points 300 \
	-size 10 -geometry =500x500

    </pre> Give it a few seconds to settle down into a stable clump, and then move the drag the mouse through it to make &quot;waves&quot;.</dd> 
<dt><b>--nowalls</b></dt> 
<dd>This will cause the balls to continue on past the edge of the screen or window. They will still be kept track of and can come back.</dd> 
<dt><b>--walls</b></dt> 
<dd>This will cause the balls to bounce when they get to the edge of the screen or window. This is the default behavior.</dd> 
<dt><b>--maxspeed</b></dt> 
<dd>Imposes a maximum speed (default). If a ball ends up going faster than this, it will be treated as though there were .9 viscosity until it is under the limit. This stops the balls from continually accelerating (which they have a tendency to do), but also causes balls moving very fast to tend to clump in the lower right corner.</dd> 
<dt><b>--nomaxspeed</b></dt> 
<dd>If this is specified, no maximum speed is set for the balls.</dd> 
<dt><b>--fast-bounce</b></dt> 
<dd>Uses the old, simple bouncing algorithm (default). This simply moves any ball that is out of bounds back to a wall and reverses its velocity. This works fine for most cases, but under some circumstances, the simplification can lead to annoying effects.</dd> 
<dt><b>--correct-bounce</b></dt> 
<dd>Uses a more intelligent bouncing algorithm. This method actually reflects the balls off the walls until they are within bounds. This can be slow if balls are bouncing a whole lot, perhaps because of -nomaxspeed.</dd> 
<dt><b>--graphmode none | x | y | both | speed</b></dt> 
<dd>For &quot;x&quot;, &quot;y&quot;, and &quot;both&quot;, displays the given velocities of each ball as a bar graph in the same window as the balls. For &quot;speed&quot;, displays the total speed of each ball. Default is &quot;none&quot;.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>DISPLAY</b> to get the default host and display number.</p>
<dl> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992, 1993, 1997 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 13-aug-92.</p>
<p>Viscosity support by Philip Edward Cutone, III.</p>
<p>Walls, speed limit options, new bouncing, graphs, and tail mode fix by Matthew Strait. 31 March 2001</p>
