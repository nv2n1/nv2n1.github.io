---
title: "menger(6)"
name: "menger"
section: "6"
letter: "m"
url: "/docs/linux/man/6-menger/"
description: "menger – 3D menger gasket fractal."
---

<p>menger – 3D menger gasket fractal.</p> <h2>SYNOPSIS</h2>
<pre><code>menger [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed number] [--depth number] [--no-wander] [--no-spin] [--spin [XYZ]] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This draws the three-dimensional variant of the recursive Menger Gasket, a cube-based fractal object analogous to the Sierpinski Tetrahedron.</p> <h2>OPTIONS</h2>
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
<dd>Number of frames before changing shape. Default: 150.</dd> 
<dt><b>--depth <i>number</i></b></dt> 
<dd>Max depth to descend. Default: 3. You probably don't have enough memory for 6.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the object should wander around the screen.</dd> 
<dt><b>--spin [XYZ]</b></dt> 
<dd>Around which axes should the object spin?</dd> 
<dt><b>--no-spin</b></dt> 
<dd>None.</dd> 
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
<p>Copyright © 2002 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
