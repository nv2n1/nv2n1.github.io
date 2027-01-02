---
title: "tronbit(6)"
name: "tronbit"
section: "6"
letter: "t"
url: "/docs/linux/man/6-tronbit/"
description: "tronbit – Yes. Yes. No. Yes. Yes. No. Yes. Yes yes yes yes yes."
---

<p>tronbit – Yes. Yes. No. Yes. Yes. No. Yes. Yes yes yes yes yes.</p> <h2>SYNOPSIS</h2>
<pre><code>tronbit [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed ratio] [--spin] [--wander] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws an animation of the character &quot;Bit&quot; from the film, <i>Tron</i>.</p>
<p>The &quot;yes&quot; state is a tetrahedron; the &quot;no&quot; state is the second stellation of an icosahedron; and the idle state oscillates between a small triambic icosahedron and the compound of an icosahedron and a dodecahedron.</p> <h2>OPTIONS</h2>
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
<dt><b>--speed <i>number</i></b></dt> 
<dd>How fast the animation should run. Less than 1 for slower, greater than 1 for faster.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Don't rotate.</dd> 
<dt><b>--no-wander</b></dt> 
<dd>Don't wander around.</dd> 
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
<p><b>X</b>(1), <b>polyhedra</b>(1), <b>dangerball</b>(1), <b>companioncube</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>TRON.</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski, who fights for the users.</p>
