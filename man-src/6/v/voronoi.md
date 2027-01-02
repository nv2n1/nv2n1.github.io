---
title: "voronoi(6)"
name: "voronoi"
section: "6"
letter: "v"
url: "/docs/linux/man/6-voronoi/"
description: "voronoi – draws a randomly-colored Voronoi tessellation"
---

<p>voronoi – draws a randomly-colored Voronoi tessellation</p> <h2>SYNOPSIS</h2>
<pre><code>voronoi [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--points int] [--point-size int] [--point-speed ratio] [--point-delay seconds] [--zoom-speed ratio] [--zoom-delay seconds] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a randomly-colored Voronoi tessellation, and periodically zooms in and adds new points. The existing points also wander around.</p>
<p>There are a set of control points on the plane, each at the center of a colored cell. Every pixel within that cell is closer to that cell's control point than to any other control point. That is what determines the cell's shapes.</p>
<p>When running in a window, you can click to insert a new point at the mouse position. Clicking on an existing point lets you drag it around.</p>
<p>This implementation takes advantage of the OpenGL depth buffer to compute the cells for us, by rendering the intersection of overlapping cones in an orthographic plane.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--points <i>int</i></b></dt> 
<dd>How many points to add each time we zoom in.</dd> 
<dt><b>--point-size <i>int</i></b></dt> 
<dd>How big to draw the stars, in pixels. 0 for no stars.</dd> 
<dt><b>--point-speed <i>ratio</i></b></dt> 
<dd>How fast the points should wander. Less than 1 for slower, greater than 1 for faster.</dd> 
<dt><b>--point-delay <i>seconds</i></b></dt> 
<dd>How quickly to insert new points, when adding.</dd> 
<dt><b>--zoom-speed <i>ratio</i></b></dt> 
<dd>How fast to zoom in. Less than 1 for slower, greater than 1 for faster.</dd> 
<dt><b>--zoom-delay <i>seconds</i></b></dt> 
<dd>Zoom in every this-many seconds.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
