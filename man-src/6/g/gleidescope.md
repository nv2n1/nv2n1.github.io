---
title: "gleidescope(6)"
name: "gleidescope"
section: "6"
letter: "g"
url: "/docs/linux/man/6-gleidescope/"
description: "gleidescope – a tiled OpenGL kaleidescope"
---

<p>gleidescope – a tiled OpenGL kaleidescope</p> <h2>SYNOPSIS</h2>
<pre><code>gleidescope [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [-delay number] [-move] [-rotate] [-zoom] [-image file] [-fps] [-size number] [-duration number]</code></pre><h2>DESCRIPTION</h2>
<p>A tiled kaleidescope using OpenGL.</p> <h2>OPTIONS</h2>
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
<dt><b>--move</b></dt> 
<dd>Move the camera.</dd> 
<dt><b>--rotate</b></dt> 
<dd>Rotate the camera.</dd> 
<dt><b>--zoom</b></dt> 
<dd>Zoom the camera in and out.</dd> 
<dt><b>--image <i>file</i></b></dt> 
<dd>The texture map to use at the end of the kaleidescope.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>The size of the hexagons being displayed [1(small)-10(large)]</dd> 
<dt><b>--duration <i>number</i></b></dt> 
<dd>The time in seconds before another image is chosen.</dd>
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
<p>Copyright © 2003 by Andrew Dean Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Andrew Dean.</p>
