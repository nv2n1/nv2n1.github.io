---
title: "hypnowheel(6)"
name: "hypnowheel"
section: "6"
letter: "h"
url: "/docs/linux/man/6-hypnowheel/"
description: "hypnowheel – draws overlapping, translucent spiral patterns"
---

<p>hypnowheel – draws overlapping, translucent spiral patterns</p> <h2>SYNOPSIS</h2>
<pre><code>hypnowheel [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay int] [--layers int] [--count int] [--twistiness float] [--speed float] [--wander] [--symmetric] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a series of overlapping, translucent spiral patterns. The tightness of their spirals fluctuates in and out.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>int</i></b></dt> 
<dd>Delay between frames, in microseconds. Default 20000.</dd> 
<dt><b>--layers <i>int</i></b></dt> 
<dd>How many different spirals to draw at once. Default 4.</dd> 
<dt><b>--count <i>int</i></b></dt> 
<dd>How many arms each spiral should have. Default 11.</dd> 
<dt><b>--twistiness <i>float</i></b></dt> 
<dd>How tightly wound the spirals can become, measured in rotations. Default 4.0 (four times around).</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Less than 1 for slower, greater than 1 for faster. Default 1.</dd> 
<dt><b>--wander</b></dt> 
<dd>If specified, then the centers of the spirals will wander around, rather than them all having the same origin.</dd> 
<dt><b>--symmetric</b></dt> 
<dd>If specified, then each pair of left-wrapping and right-wrapping spirals will be mirror images of each other.</dd> 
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
<p>Copyright © 2008 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
