---
title: "mirrorblob(6)"
name: "mirrorblob"
section: "6"
letter: "m"
url: "/docs/linux/man/6-mirrorblob/"
description: "mirrorblob – Draws a wobbly blob that distorts the image behind it."
---

<p>mirrorblob – Draws a wobbly blob that distorts the image behind it.</p> <h2>SYNOPSIS</h2>
<pre><code>mirrorblob [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--wire] [--delay number] [--fog] [--walls] [--colour] [--texture] [--offset-texture] [--blend] [--antialias] [--resolution number] [--bumps number] [--fade-time number] [--hold-time number] [--zoom number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a wobbling blob, making use of alpha blending, fog, textures, and lighting, plus a ``frames per second'' meter so that you can tell how fast your graphics card is... Requires OpenGL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window. <b>--wire</b> Render in wireframe instead of solid.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
<dt><b>--fog | --no-fog</b></dt> 
<dd>Whether to enable fog.</dd> 
<dt><b>--walls | --no-walls</b></dt> 
<dd>Add walls for blob to hit.</dd> 
<dt><b>--colour | --no-colour</b></dt> 
<dd>Draw coloured blob. If also textured, the texture will have color mixed in.</dd> 
<dt><b>--texture | --no-texture</b></dt> 
<dd>Whether to wrap a texture image on the blob.</dd> 
<dt><b>--offset_texture | --no-offset_texture</b></dt> 
<dd>Whether to ofset the texture calculations to only use a region of the image <br/> under the blob. This works well with a semi-transparent blob.</dd> 
<dt><b>--blend | --no-blend</b></dt> 
<dd>Whether to draw a transparent blob. (see also offset_texture above)</dd> 
<dt><b>--antialias | --no-antialias</b></dt> 
<dd>Whether to antialias lines.</dd> 
<dt><b>--resolution <i>number</i></b></dt> 
<dd>Resolution of the tessellation used to calculate and draw the blob. Larger <br/> numbers give a smoother blob but increase calculation times exponentially.</dd> 
<dt><b>--bumps <i>number</i></b></dt> 
<dd>Number of bumps used to distort the blob.</dd> 
<dt><b>--hold-time <i>number</i></b></dt> 
<dd>Time until loading a new image.</dd> 
<dt><b>--fade-time <i>number</i></b></dt> 
<dd>Time taken to transition between images.</dd> 
<dt><b>--zoom <i>number</i></b></dt> 
<dd>Size multiplier for blob.</dd> 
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
<p>Copyright © 2003 by Jon Dowdall. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jon Dowdall.</p>
