---
title: "geodesicgears(6)"
name: "geodesicgears"
section: "6"
letter: "g"
url: "/docs/linux/man/6-geodesicgears/"
description: "geodesicgears – gears on the surface of a sphere."
---

<p>geodesicgears – gears on the surface of a sphere.</p> <h2>SYNOPSIS</h2>
<pre><code>geodesicgears [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--timeout number] [--labels] [--numbers] [--wireframe] [--wander] [--no-spin] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>A set of meshed gears arranged on the surface of a sphere.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds).</dd> 
<dt><b>--timeout <i>number</i></b></dt> 
<dd>Duration before switching to a new model. 5 - 120 seconds. Default: 20.</dd> 
<dt><b>--labels | --no-labels</b></dt> 
<dd>Whether to show the number of gears and teeth. Default: no.</dd> 
<dt><b>--numbers | --no-numbers</b></dt> 
<dd>Whether to label the gears with ID numbers. Default: no.</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the object should wander around the screen.</dd> 
<dt><b>--spin | --no-spin</b></dt> 
<dd>Whether the object should spin.</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Whether to show a frames-per-second display at the bottom of the screen.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>geodesic</b>(6x), <b>pinion</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
