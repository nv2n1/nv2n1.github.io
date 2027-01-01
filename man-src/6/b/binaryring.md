---
title: "binaryring(6)"
name: "binaryring"
section: "6"
letter: "b"
url: "/docs/linux/man/6-binaryring/"
description: "binaryring – A system of path tracing particles evolves continuously from an initial creation."
---

<p>binaryring – A system of path tracing particles evolves continuously from an initial creation.</p> <h2>SYNOPSIS</h2>
<pre><code>binaryring [--fps] [--install] [--noinstall] [--mono] [--root] [--window-id number] [--visual visual] [--window] [--window-id window-id] [--color] [--no-color] [--growth-delay delayms] [--particle-number particles] [--ring-radius radius]</code></pre><h2>DESCRIPTION</h2>
<p>A system of path tracing particles evolves continuously from an initial circular creation. Ages of darkness play arbitrarily with ages of light.</p> <h2>OPTIONS</h2>
<p><i>binaryring</i> accepts the following options:</p>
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
<dt><b>--growth-delay <i>delayms</i> (Default: <i>10000</i>)</b></dt> 
<dd>Delay in ms between growth cycles. More delay, slower (but less CPU intensive).</dd> 
<dt><b>--particles-number <i>particles</i> (Default: <i>5000</i>)</b></dt> 
<dd>The number of particles in the system. With more particles the fps can also be affected.</dd> 
<dt><b>--ring-radius <i>radius</i> (Default: <i>40</i>)</b></dt> 
<dd>The radius of the ring where the particles are born, in pixels.</dd>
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
<p>Based on code © 2003 by J. Tarbell &lt;complex@complexification.net&gt;. <br/> XScreenSaver port: Emilio Del Tessandoro &lt;emilio.deltessa@gmail.com&gt;</p> <h2>AUTHOR</h2>
<p>Patrick Leiser &lt;patrick27leiser@yahoo.org&gt;, Mar 2020. <br/> Emilio Del Tessandoro &lt;emilio.deltessa@gmail.com&gt;, Aug 2014.</p>
