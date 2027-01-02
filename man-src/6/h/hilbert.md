---
title: "hilbert(6)"
name: "hilbert"
section: "6"
letter: "h"
url: "/docs/linux/man/6-hilbert/"
description: "hilbert – 3D Hilbert fractal."
---

<p>hilbert – 3D Hilbert fractal.</p> <h2>SYNOPSIS</h2>
<pre><code>hilbert [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed ratio] [--depth number] [--spin] [--wander] [-2d] [-3d] [--closed] [--open] [--max-depth number] [--thickness ratio] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This draws the recursive Hilbert space-filling curve, in both 2D and 3D variants. It incrementally animates the growth and recursion to the maximum depth, then unwinds it back.</p>
<p>The Hilbert path is a single contiguous line that can fill a volume without crossing itself. As a data structure, Hilbert paths are useful because ordering along the curve preserves locality: points that close together along the curve are also close together in space. The converse is often, but not always, true. The coloration reflects this.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds.).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>How fast the animation should run. Less than 1 for slower, greater than 1 for faster.</dd> 
<dt><b>--max-depth <i>number</i></b></dt> 
<dd>Max depth to descend. Default: 5, which peaks at around half a million polygons.</dd> 
<dt><b>--spin</b></dt> 
<dd><b>--no-spin</b> Whether to rotate the object. Default: true.</dd> 
<dt><b>--wander</b></dt> 
<dd><b>--no-wander</b> Whether to wander the object around on the screen. Default: false;</dd> 
<dt><b>-2d</b></dt> 
<dd><b>-3d</b> Whether to draw the 2D or 3D variant. Default: random.</dd> 
<dt><b>--closed</b></dt> 
<dd><b>--open</b> Whether to draw the open or closed-path variant. Default: random.</dd> 
<dt><b>--thickness <i>ratio</i></b></dt> 
<dd>How thick the lines should be. Default: 0.25.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
