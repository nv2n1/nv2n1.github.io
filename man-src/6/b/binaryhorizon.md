---
title: "binaryhorizon(6)"
name: "binaryhorizon"
section: "6"
letter: "b"
url: "/docs/linux/man/6-binaryhorizon/"
description: "binaryhorizon – A system of path tracing particles evolves continuously."
---

<p>binaryhorizon – A system of path tracing particles evolves continuously.</p> <h2>SYNOPSIS</h2>
<pre><code>binaryhorizon [--fps] [--install] [--noinstall] [--mono] [--root] [--window-id number] [--visual visual] [--window] [--window-id window-id] [--color] [--no-color] [--growth-delay delayms] [--particle-number particles] [--duration secs] [--bicolor] [--monocolor]</code></pre><h2>DESCRIPTION</h2>
<p>A system of path tracing particles evolves continuously from an initial horizon, alternating between colors.</p> <h2>OPTIONS</h2>
<p><i>binaryhorizon</i> accepts the following options:</p>
<dl> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--noinstall</b></dt> 
<dd>Don't install a private colormap for the window.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--window-id <i>window-id</i></b></dt> 
<dd>Specify which window id to use.</dd> 
<dt><b>--color (Default)</b></dt> 
<dd>Particles have random generated colors that gradually change over time.</dd> 
<dt><b>--no-color</b></dt> 
<dd>Use the original black and white visualization.</dd> 
<dt><b>--bicolor (Default)</b></dt> 
<dd>Particles have 2 random colors, starting as white and black.</dd> 
<dt><b>--monocolor</b></dt> 
<dd>Particles have 2 colors, one starting as white and gradually changing, and one staying black.</dd> 
<dt><b>--fade (Default)</b></dt> 
<dd>Particles gradually fade between colors over time.</dd> 
<dt><b>--no-fade</b></dt> 
<dd>Every particle is a random color.</dd> 
<dt><b>--growth-delay <i>delayms</i> (Default: <i>10000</i>)</b></dt> 
<dd>Delay in ms between growth cycles. More delay, slower (but less CPU intensive).</dd> 
<dt><b>--particles-number <i>particles</i> (Default: <i>5000</i>)</b></dt> 
<dd>The number of particles in the system. With more particles the fps can also be affected.</dd> 
<dt><b>--duration <i>secs</i> (Default: <i>30</i>)</b></dt> 
<dd>How long between full resets.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> http://complexification.net/</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020 by Patrick Leiser &lt;patrick27leiser@yahoo.com&gt;. <br/> Based on code © 2003 by J. Tarbell &lt;complex@complexification.net&gt;. <br/> XScreenSaver port: Emilio Del Tessandoro &lt;emilio.deltessa@gmail.com&gt;</p> <h2>AUTHOR</h2>
<p>Patrick Leiser &lt;patrick27leiser@yahoo.org&gt;, Mar 2020. <br/> J. Tarbell &lt;complex@complexification.net&gt;, Jun 2003. <br/> Emilio Del Tessandoro &lt;emilio.deltessa@gmail.com&gt;, Aug 2014.</p>
