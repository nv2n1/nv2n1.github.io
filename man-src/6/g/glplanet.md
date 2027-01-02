---
title: "glplanet(6)"
name: "glplanet"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glplanet/"
description: "glplanet – rotating 3d texture-mapped planet."
---

<p>glplanet – rotating 3d texture-mapped planet.</p> <h2>SYNOPSIS</h2>
<pre><code>glplanet [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--image file] [--image2 file] [--mode string] [--resolution number] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a planet bouncing around in space. The built-in images are day and night maps of the Earth, but you can wrap any Equirectangular-projected map onto the sphere, e.g., the planetary textures included with <i>ssystem.</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).</dd> 
<dt><b>--image <i>file</i></b></dt> 
<dd>The day texture map to wrap around the planet's surface.</dd> 
<dt><b>--image2 <i>file</i></b></dt> 
<dd>The night texture map to wrap around the planet's surface. The two will be blended together at the dusk terminator.</dd> 
<dt><b>--mode globe</b></dt> 
<dd>All is right with the world.</dd> 
<dt><b>--mode equirectangular</b></dt> 
<dd>Wat.</dd> 
<dt><b>--mode mercator</b></dt> 
<dd>Good day, Sir. I said GOOD DAY.</dd> 
<dt><b>--resolution</b></dt> 
<dd>The resolution of the planetary mesh. Default: 128.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b>dymaxionmap</b>(6x) <b>ssystem</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2018 by David Konerding and Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>David Konerding and Jamie Zawinski.</p>
