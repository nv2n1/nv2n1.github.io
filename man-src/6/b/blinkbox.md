---
title: "blinkbox(6)"
name: "blinkbox"
section: "6"
letter: "b"
url: "/docs/linux/man/6-blinkbox/"
description: "blinkbox – shows a ball inside a box."
---

<p>blinkbox – shows a ball inside a box.</p> <h2>SYNOPSIS</h2>
<pre><code>blinkbox [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--wireframe] [--boxsize number] [--dissolve] [--fade] [--no-blur] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Shows a ball contained inside of a bounding box. Colored blocks blink in when the ball hits the edges.</p> <h2>OPTIONS</h2>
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
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--boxsize</b></dt> 
<dd>Sets the size of the colored boxes. Should be between 1 and 8. Default: 2</dd> 
<dt><b>--dissolve | --no-dissolve</b></dt> 
<dd>Boxes shrink instead of just vanishing.</dd> 
<dt><b>--fade | --no-fade</b></dt> 
<dd>Boxes fade to transparency instead of just vanishing.</dd> 
<dt><b>--blur | --no-blur</b></dt> 
<dd>Enable or disable motion blur on the ball. Default: blurry.</dd> 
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
<p>Copyright © 2003 by Jeremy English. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jeremy English. Motion blur by John Boero.</p>
