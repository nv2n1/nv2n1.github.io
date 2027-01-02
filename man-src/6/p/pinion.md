---
title: "pinion(6)"
name: "pinion"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pinion/"
description: "pinion – draws a scrolling sequence of interconnected gears"
---

<p>pinion – draws a scrolling sequence of interconnected gears</p> <h2>SYNOPSIS</h2>
<pre><code>pinion [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay usecs] [--scroll ratio] [--spin ratio] [--size ratio] [--max-rpm int] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pinion</i> program draws an interconnected set of gears moving across the screen.</p> <h2>OPTIONS</h2>
<p><i>pinion</i> accepts the following options:</p>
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
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between frames of the animation, in microseconds: default 15000.</dd> 
<dt><b>--spin <i>ratio</i></b></dt> 
<dd>How fast the gears should spin; default 1.0. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--scroll <i>ratio</i></b></dt> 
<dd>How fast the gears should scroll past the screen; default 1.0. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--size <i>ratio</i></b></dt> 
<dd>How big the gears should be, on average; default 1.0. 2.0 means twice as large, 0.5 means half as large.</dd> 
<dt><b>--max-rpm <i>integer</i></b></dt> 
<dd>If any gear exceeds the maximum RPM, the current gear train is broken there, and we start a new train. Default: 900 RPM. (At 30 FPS, that's about half a rotation per frame.)</dd> 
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
<p><b>gears</b>(6x), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>X</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 12-Dec-2004.</p>
