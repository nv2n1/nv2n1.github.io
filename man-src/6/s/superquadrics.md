---
title: "superquadrics(6)"
name: "superquadrics"
section: "6"
letter: "s"
url: "/docs/linux/man/6-superquadrics/"
description: "superquadrics – morphing 3d shapes."
---

<p>superquadrics – morphing 3d shapes.</p> <h2>SYNOPSIS</h2>
<pre><code>superquadrics [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--spinspeed number] [--count number] [--cycles number] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Ed Mackey reports that he wrote the first version of this program in BASIC on a Commodore 64 in 1987, as a 320x200 black and white wireframe. Now it is GL and has specular reflections.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 40000 (0.04 seconds.).</dd> 
<dt><b>--spinspeed <i>number</i></b></dt> 
<dd>0.1 - 15.0. Default: 5.0.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>0 - 100. Default: 25.</dd> 
<dt><b>--cycles <i>number</i></b></dt> 
<dd>0 - 100. Default: 40.</dd> 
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
<p>Copyright © 2002 by Ed Mackey. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Ed Mackey.</p>
