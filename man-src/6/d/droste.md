---
title: "droste(6)"
name: "droste"
section: "6"
letter: "d"
url: "/docs/linux/man/6-droste/"
description: "droste – screen saver."
---

<p>droste – screen saver.</p> <h2>SYNOPSIS</h2>
<pre><code>droste [--display host:display.screen] [--visual visual] [--window] [--root] [--delay number] [--duration seconds] [--speed ratio] [--r1 ratio] [--r2 ratio] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Mise en abyme: infinite spiral recursion within images.</p>
<p>Works best with images that have a central circular feature.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds).</dd> 
<dt><b>--duration <i>number</i></b></dt> 
<dd>How long until loading a new image, in seconds. Default: 2 minutes.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed of zooming into the image. 2.0 means twice as fast, 0.5 means half as fast. Negative to zoom out.</dd> 
<dt><b>--r1 <i>number</i></b></dt> 
<dd>Inner radius of the spiral. Default: 0.2.</dd> 
<dt><b>--r2 <i>number</i></b></dt> 
<dd>Outer radius of the spiral. Default: 0.7.</dd> 
<dt><b>--fps | --no--fps</b></dt> 
<dd>Whether to show a frames-per-second display at the bottom of the screen.</dd>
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
<p>Copyright © 2023 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
