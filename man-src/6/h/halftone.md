---
title: "halftone(6)"
name: "halftone"
section: "6"
letter: "h"
url: "/docs/linux/man/6-halftone/"
description: "halftone – simple halftone pattern of moving mass points"
---

<p>halftone – simple halftone pattern of moving mass points</p> <h2>SYNOPSIS</h2>
<pre><code>halftone [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--count number] [--spacing number] [--sizefactor number] [--delay number] [--minmass number] [--maxmass number] [--minspeed number] [--maxspeed number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws the gravity force in each point on the screen seen through a halftone dot pattern. The gravity force is calculated from a set of moving mass points. View it from a distance for best effect.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>How many mass points to move around. Default: 10</dd> 
<dt><b>--spacing <i>number</i></b></dt> 
<dd>Distance between each halftone dot. Default: 14</dd> 
<dt><b>--sizefactor <i>number</i></b></dt> 
<dd>How big each halftone dot should be drawn compared to the spacing value. Default: 1.5</dd> 
<dt><b>--minmass <i>number</i></b></dt> 
<dd>The minimum mass of each mass point. Default: 0.001</dd> 
<dt><b>--maxmass <i>number</i></b></dt> 
<dd>The maximum mass of each mass point. Default: 0.02</dd> 
<dt><b>--minspeed <i>number</i></b></dt> 
<dd>The minimum speed of each mass point. Default: 0.001</dd> 
<dt><b>--maxspeed <i>number</i></b></dt> 
<dd>The maximum speed of each mass point. Default: 0.02 <b>--delay <i>number</i></b> Per-frame delay, in microseconds. Default: 10000</dd> 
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
<p>Copyright © 2002 by Peter Jaric. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Peter Jaric</p>
