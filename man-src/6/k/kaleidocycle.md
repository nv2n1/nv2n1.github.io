---
title: "kaleidocycle(6)"
name: "kaleidocycle"
section: "6"
letter: "k"
url: "/docs/linux/man/6-kaleidocycle/"
description: "kaleidocycle – draws twistable rings of tetrahedra"
---

<p>kaleidocycle – draws twistable rings of tetrahedra</p> <h2>SYNOPSIS</h2>
<pre><code>kaleidocycle [--display host:display.screen] [--window] [--root] [--window-id number] [--visual visual] [--delay microseconds] [--count number] [--speed number] [--wander] [--no-wander] [--spin axes] [--no-spin] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kaleidocycle</i> program draws a ring composed of tetrahedra connected at the edges that twists and rotates toroidally. Segments are occasionally inserted or removed.</p> <h2>OPTIONS</h2>
<p><i>kaleidocycle</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>The initial number of segments. Default 16. Must be 8 or greater, and an even number.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Adjust the animation speed. 0.5 for half as fast, 2.0 for twice as fast.</dd> 
<dt><b>--wander</b></dt> 
<dd>Move the text around the screen. This is the default.</dd> 
<dt><b>--no-wander</b></dt> 
<dd>Keep the text centered on the screen.</dd> 
<dt><b>--spin</b></dt> 
<dd>Which axes around which the text should spin. The default is &quot;Z&quot;, meaning rotate the object the plane of the screen only.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Don't spin the text at all: the same as <b>--spin &quot;&quot;</b>.</dd> 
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
<p>Copyright © 2001-2013 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
