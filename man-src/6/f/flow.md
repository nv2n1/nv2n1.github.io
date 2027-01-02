---
title: "flow(6)"
name: "flow"
section: "6"
letter: "f"
url: "/docs/linux/man/6-flow/"
description: "flow – strange attractors."
---

<p>flow – strange attractors.</p> <h2>SYNOPSIS</h2>
<pre><code>flow [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--count number] [--cycles number] [--periodic|--no-periodic] [--search|--no-search] [--rotate|--no-rotate] [--ride|--no-ride] [--box|--no-box] [--dbuf|--no-dbuf] [--ncolors number] [--delay number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Strange attractors formed of flows in a 3D differential equation phase space. Features the popular attractors described by <b>Lorentz</b>, <b>Roessler</b>, <b>Birkhoff</b> and <b>Duffing</b>, and can discover entirely new attractors by itself.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of particles in the flow. Default: 3000</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Length of particle trails. Negative values indicate randomness. The computational load of a given flow depends on (particle count) * (trail length). Default: -10</dd> 
<dt><b>--cycles <i>number</i></b></dt> 
<dd>Timeout before changing objects. 0 - 800000. Default: 10000.</dd> 
<dt><b>--periodic</b></dt> 
 
<dt><b>--no-periodic</b></dt> 
<dd>turn on/off periodic attractors. These are flows in 2 dependent variables, with a periodic dependence on a third independent variable (eg time). Flow will sometimes choose to start all the particles in the same phase to illustrate the flow's cross-section. Default: on</dd> 
<dt><b>--search</b></dt> 
 
<dt><b>--no-search</b></dt> 
<dd>turn on/off search for new attractors. If this is enabled, a fraction of the computing cycles is directed to searching a 60-dimensional parameter space for new strange attractors. If periodic flows are enabled, these can be searched too. Watch carefully - you are quite likely to see mathematical objects that have never been seen before, and since the parameters are not recorded, you'll probably never see them again! Default: on</dd> 
<dt><b>--rotate</b></dt> 
 
<dt><b>--no-rotate</b></dt> 
<dd>turn on/off rotating around attractor. Default: on</dd> 
<dt><b>--ride</b></dt> 
 
<dt><b>--no-ride</b></dt> 
<dd>turn on/off ride in the flow. Default: on <p>If both -rotate and -ride are enabled the viewpoint will occasionally fly between the two views.</p> </dd> 
<dt><b>--box</b></dt> 
 
<dt><b>--no-box</b></dt> 
<dd>turn on/off bounding box. Default: on</dd> 
<dt><b>--dbuf</b></dt> 
 
<dt><b>--no-dbuf</b></dt> 
<dd>turn on/off double buffering. If Flow runs slowly in full screen, but fast in a smaller window (eg on old graphics cards with too little memory), try turning this option off. Default: on</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>Number of Colors. Default: 200.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996 by Tim Auckland &lt;Tim.Auckland@Procket.com&gt; Incorporating some code from Stephen Davies Copyright (c) 2000</p>
<p>Search code based on techniques described in &quot;Strange Attractors: Creating Patterns in Chaos&quot; by Julien C. Sprott</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p>
<p>This file is provided AS IS with no warranties of any kind. The author shall have no liability with respect to the infringement of copyrights, trade secrets or any patents by this file or any part thereof. In no event will the author be liable for any lost revenue or profits or other special, indirect and consequential damages.</p>
<p>Adapted from swarm.c Copyright (c) 1991 by Patrick J. Naughton.</p>
<p>Adapted from xswarm by Jeff Butterworth. (butterwo@ncsc.org).</p> <h2>AUTHOR</h2>
<p>Tim Auckland</p>
