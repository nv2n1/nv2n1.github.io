---
title: "hextrail(6)"
name: "hextrail"
section: "6"
letter: "h"
url: "/docs/linux/man/6-hextrail/"
description: "hextrail – screen saver."
---

<p>hextrail – screen saver.</p> <h2>SYNOPSIS</h2>
<pre><code>hextrail [--display host:display.screen] [--visual visual] [--window] [--root] [--delay number] [--speed number] [--count number] [--thickness number] [--no-wander] [--no-spin] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>A network of colorful lines grows upon a hexagonal substrate.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Frame rate. 0 - 100000. Default: 30000.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed.	0.1 - 20. Default: 1.0.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Hexagon Size. 2 - 80.	Default: 20.</dd> 
<dt><b>--thickness <i>number</i></b></dt> 
<dd>Line Thickness. 0.01 - 0.5. Default: 0.15.</dd> 
<dt><b>--no-wander | --no--no-wander</b></dt> 
<dd>Wander. Boolean.</dd> 
<dt><b>--no-spin | --no--no-spin</b></dt> 
<dd>Spin. Boolean.</dd> 
<dt><b>--wireframe | --no--wireframe</b></dt> 
<dd>Wireframe. Boolean.</dd> 
<dt><b>--fps | --no--fps</b></dt> 
<dd>Show frame rate. Boolean.</dd>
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
<p>Copyright © 2022 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
