---
title: "glhanoi(6)"
name: "glhanoi"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glhanoi/"
description: "glhanoi – OpenGL Towers of Hanoi"
---

<p>glhanoi – OpenGL Towers of Hanoi</p> <h2>SYNOPSIS</h2>
<pre><code>glhanoi [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--count number] [--poles number] [--speed number] [--wireframe] [--light] [--texture] [--fog] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Implementation of Towers of Hanoi in OpenGL</p> <h2>OPTIONS</h2>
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
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of disks. Default: 7.</dd> 
<dt><b>--poles <i>number</i></b></dt> 
<dd>Number of poles. Default: random from 3 to disks+1.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed multiplier (for smallest disks). Default: 1.</dd> 
<dt><b>--trails <i>number</i></b></dt> 
<dd>Length of disk trails, in seconds. Default: 2.</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--fog | --no-fog</b></dt> 
<dd>Render in fog.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--light | -no-light</b></dt> 
<dd>Whether the scene is lit.</dd> 
<dt><b>--texture | --no-texture</b></dt> 
<dd>Render with textures instead of solid.</dd>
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
<p>Copyright © 2004 by Dave Atkinson. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Dave Atkinson.</p>
