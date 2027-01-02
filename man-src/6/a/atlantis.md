---
title: "atlantis(6)"
name: "atlantis"
section: "6"
letter: "a"
url: "/docs/linux/man/6-atlantis/"
description: "atlantis – draw swimming sharks, whales, and dolphins."
---

<p>atlantis – draw swimming sharks, whales, and dolphins.</p> <h2>SYNOPSIS</h2>
<pre><code>atlantis [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--whalespeed number] [--delay number] [--size number] [--count number] [--no-texture] [--gradient] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This is xfishtank writ large: a GL animation of a number of sharks, dolphins, and whales. The swimming motions are great.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--whalespeed <i>number</i></b></dt> 
<dd>Whale Speed. 0 - 1000. Default: 250.</dd> 
<dt><b>--cycles <i>number</i></b></dt> 
<dd>Shark Speed. Default: 100.</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Shark Proximity. 100 - 10000.	Default: 6000.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of Sharks. 0 - 20. Default: 4.</dd> 
<dt><b>--texture | --no-texture</b></dt> 
<dd>Whether to show shimmering water.</dd> 
<dt><b>--gradient</b></dt> 
<dd>Whether to draw a gradient on the background, making it darker at the bottom.</dd> 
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
<p>Copyright © 2002 by Mark Kilgard. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Mark Kilgard.</p>
