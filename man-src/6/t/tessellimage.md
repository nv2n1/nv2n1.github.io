---
title: "tessellimage(6)"
name: "tessellimage"
section: "6"
letter: "t"
url: "/docs/linux/man/6-tessellimage/"
description: "tessellimage – Converts an image to triangles using Delaunay tessellation."
---

<p>tessellimage – Converts an image to triangles using Delaunay tessellation.</p> <h2>SYNOPSIS</h2>
<pre><code>tessellimage [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--duration number] [--duration2 number] [--max-depth number] [--max-resolution pixels] [--no-outline] [--no-fill-screen] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Converts an image to triangles using Delaunay tessellation, and animates the result at various depths. More triangles are allocated to visually complex parts of the image. This is accomplished by first computing the first derivative of the image: the distance between each pixel and its neighbors. Then the Delaunay control points are chosen by selecting those pixels whose distance value is above a certain threshold: those are the pixels that have the largest change in color/brightness.</p> <h2>OPTIONS</h2>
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
<dt><b>--duration <i>number</i></b></dt> 
<dd>Length of time until loading a new image. Default: 2 minutes.</dd> 
<dt><b>--duration2 <i>number</i></b></dt> 
<dd>Length of time until increasing or decreasing the triangulation depth. Default: 0.4 seconds.</dd> 
<dt><b>--max-depth <i>number</i></b></dt> 
<dd>The maximum number of triangles to render. Default: 40000.</dd> 
<dt><b>--max-resolution <i>pixels</i></b></dt> 
<dd>The size of the loaded image will be constrained to this width or height, to reduce the number of pixels examined. Think of it as an initial low-pass filter. Default 1024.</dd> 
<dt><b>--outline | --no-outline</b></dt> 
<dd>Whether to outline the triangles.</dd> 
<dt><b>--fill-screen | --no-fill-screen</b></dt> 
<dd>Whether to zoom in on the image to completely fill the screen, or to center it.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2018 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
