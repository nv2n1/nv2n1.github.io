---
title: "circuit(6)"
name: "circuit"
section: "6"
letter: "c"
url: "/docs/linux/man/6-circuit/"
description: "circuit – animates a number of 3D electronic components."
---

<p>circuit – animates a number of 3D electronic components.</p> <h2>SYNOPSIS</h2>
<pre><code>circuit [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--parts number] [--no-spin] [--rotate] [--speed number] [--no-light] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Animates a number of 3D electronic components.</p> <h2>OPTIONS</h2>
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
<dt><b>--parts <i>number</i></b></dt> 
<dd>Number of parts. Default: 10.</dd> 
<dt><b>--spin | --no-spin</b></dt> 
<dd>Whether the objects should spin.</dd> 
<dt><b>--rotate | --no-rotate</b></dt> 
<dd>Whether the scene should spin.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Rotation speed, 0 - 100. Default: 1.</dd> 
<dt><b>--light | --no-light</b></dt> 
<dd>Whether to use lighting, or flat coloring.</dd> 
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
<p>Copyright © 2002 by Ben Buxton. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Ben Buxton.</p>
