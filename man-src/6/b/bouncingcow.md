---
title: "bouncingcow(6)"
name: "bouncingcow"
section: "6"
letter: "b"
url: "/docs/linux/man/6-bouncingcow/"
description: "bouncingcow – a happy cow on a trampoline in 3D. Moo."
---

<p>bouncingcow – a happy cow on a trampoline in 3D. Moo.</p> <h2>SYNOPSIS</h2>
<pre><code>bouncingcow [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed number] [--count number] [--mathematical] [--texture filename] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>It's very silly.</p> <h2>OPTIONS</h2>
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
<dd>How fast the cow bounces. Larger for faster. Default: 1.0.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>How many cows! Default 1.</dd> 
<dt><b>--texture <i>filename</i></b></dt> 
<dd>An image file to paint on the cow's hide. <p>Note that on most systems, GL textures must have dimensions that are a power of two.</p> </dd> 
<dt><b>--mathematical</b></dt> 
<dd>Periodically transition to display mathematically ideal cows (spherical, frictionless).</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Jamie Zawinski. Moo. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. Moo. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty. Moo.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
