---
title: "piecewise(6)"
name: "piecewise"
section: "6"
letter: "p"
url: "/docs/linux/man/6-piecewise/"
description: "piecewise – lots of moving circles intersecting in interesting ways."
---

<p>piecewise – lots of moving circles intersecting in interesting ways.</p> <h2>SYNOPSIS</h2>
<pre><code>piecewise [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--count number] [--ncolors number] [--colorspeed number] [--minradius number] [--maxradius number] [--no-db] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This draws a bunch of moving circles which switch from visibility to invisibility when they intersect.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 5000 (0.01 seconds.).</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of circles. Default: 32.</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>Number of colors, only one of which is used at a time. Default: 256.</dd> 
<dt><b>--colorspeed <i>number</i></b></dt> 
<dd>How fast the color changes (0 - 100). Default: 10.</dd> 
<dt><b>--minradius <i>number</i></b></dt> 
<dd>Minimum circle radius (as a proportion of screen height). Default: 0.05.</dd> 
<dt><b>--maxradius <i>number</i></b></dt> 
<dd>Maximum circle radius (as a proportion of screen height). Default: 0.2.</dd> 
<dt><b>--db | --no-db</b></dt> 
<dd>Whether to double buffer.</dd> 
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
<p>Copyright © 2003 by Geoffrey Irving. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Geoffrey Irving.</p>
