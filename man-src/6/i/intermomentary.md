---
title: "intermomentary(6)"
name: "intermomentary"
section: "6"
letter: "i"
url: "/docs/linux/man/6-intermomentary/"
description: "intermomentary – Visualize the momentary and aggregate intersections between slowly moving circles."
---

<p>intermomentary – Visualize the momentary and aggregate intersections between slowly moving circles.</p> <h2>SYNOPSIS</h2>
<pre><code>intermomentary [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--foreground color] [--background color] [--num-discs disc count] [--draw-delay delayms] [--max-riders maxr] [--max-radius maxradius] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The Intersection Momentary is a fun visualization defining the relationships between objects with Casey Reas, William Ngan, and Robert Hodgin. Commissioned for display at the Whitney Museum of American Art.</p>
<p>A surface filled with 100 medium to small sized circles. Each circle has a different size and direction, but moves at the same slow rate. Display:</p>
<p> <br/> A. The instantaneous intersections of the circles. <br/> B. The aggregate intersections of the circles.</p>
<p>The circles begin with a radius of 1 pixel and slowly increase to some arbitrary size. Circles are drawn with small moving points along the perimeter. The intersections are rendered as glowing orbs. Glowing orbs are rendered only when a perimeter point moves past the intersection point.</p> <h2>OPTIONS</h2>
<p>Intermomentary accepts the following options:</p>
<dl> 
<dt><b>--num-discs <i>disc count</i> (Default: <i>85</i>)</b></dt> 
<dd>Number of slowly moving and growing discs to use. The more discs, the more CPU power.</dd> 
<dt><b>--draw-delay <i>delayms</i> (Default: <i>30000</i>)</b></dt> 
<dd>Delay in ms between drawing cycles. More delay, slower (but smoother and less CPU intensive.) art.</dd> 
<dt><b>--max-riders <i>maxrider</i> (Default: <i>40</i>)</b></dt> 
<dd>Maximum number of 'riders', single dots moving around the edge of the discs.</dd> 
<dt><b>--max-radius <i>maxradius</i> (Default: <i>100</i>)</b></dt> 
<dd>Maximum possible radius of a disc.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd>
</dl> <h2>BUGS</h2>
<p>Setting the background to anything besides black confuses the intensity algorithm and will look terrible.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by J. Tarbell &lt;complex@complexification.net&gt;. <br/> XScreenSaver port: Mike Kershaw &lt;dragorn@kismetwireless.net&gt;</p> <h2>AUTHOR</h2>
<p>J. Tarbell &lt;complex@complexification.net&gt;, Jun 2003. <br/> Mike Kershaw &lt;dragorn@kismetwireless.net&gt;, Oct 2004.</p>
