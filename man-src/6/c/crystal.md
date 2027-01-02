---
title: "crystal(6)"
name: "crystal"
section: "6"
letter: "c"
url: "/docs/linux/man/6-crystal/"
description: "crystal – kaleidescope."
---

<p>crystal – kaleidescope.</p> <h2>SYNOPSIS</h2>
<pre><code>crystal [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--grid] [--no-cell] [--centre] [--nx number] [--ny number] [--count number] [--delay number] [--ncolors number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Moving polygons, similar to a kaleidescope (more like a kaleidescope than the hack called `kaleid,' actually.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--grid | --no-grid</b></dt> 
<dd>Whether to draw grid.</dd> 
<dt><b>--cell | --no-cell</b></dt> 
<dd>Whether to draw the cell.</dd> 
<dt><b>--centre | --no-centre</b></dt> 
<dd>Whether to center on screen</dd> 
<dt><b>--nx <i>number</i></b></dt> 
<dd>Horizontal Symmetries.	-10 - 10. Default: -3.</dd> 
<dt><b>--ny <i>number</i></b></dt> 
<dd>Vertical Symmetries. -10 - 10. Default: -3.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Count.	-5000 - 5000. Default: -500.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 60000 (0.06 seconds.).</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>Number of Colors. Default: 100.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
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
<p>Copyright © 2002 by Jouk Jansen. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jouk Jansen.</p>
