---
title: "blaster(6)"
name: "blaster"
section: "6"
letter: "b"
url: "/docs/linux/man/6-blaster/"
description: "blaster – simulation of space combat"
---

<p>blaster – simulation of space combat</p> <h2>SYNOPSIS</h2>
<pre><code>blaster [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--num_robots number] [--num_lasers number] [--num_stars number] [--delay number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a simulation of flying space-combat robots (cleverly disguised as colored circles) doing battle in front of a moving star field.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--num_robots <i>number</i></b></dt> 
<dd>Robots. 2 - 50. Default: 5.</dd> 
<dt><b>--num_lasers <i>number</i></b></dt> 
<dd>Lasers. 1 - 100. Default: 3.</dd> 
<dt><b>--num_stars <i>number</i></b></dt> 
<dd>Stars.	5 - 200. Default: 50.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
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
<p>Copyright © 2002 by Jonathan Lin. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jonathan Lin.</p>
