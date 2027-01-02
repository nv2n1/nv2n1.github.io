---
title: "euler2d(6)"
name: "euler2d"
section: "6"
letter: "e"
url: "/docs/linux/man/6-euler2d/"
description: "euler2d – two dimensional incompressible inviscid fluid flow."
---

<p>euler2d – two dimensional incompressible inviscid fluid flow.</p> <h2>SYNOPSIS</h2>
<pre><code>euler2d [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--count number] [--eulertail number] [--cycles number] [--ncolors number] [--delay number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Simulates two dimensional incompressible inviscid fluid flow.</p> <h2>OPTIONS</h2>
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
<dd>Particles. 2 - 5000. Default: 1024.</dd> 
<dt><b>--eulertail <i>number</i></b></dt> 
<dd>Trail Length. 2 - 500. Default: 10.</dd> 
<dt><b>--cycles <i>number</i></b></dt> 
<dd>Duration. 100 - 5000.	Default: 3000.</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>Number of Colors. Default: 64.</dd> 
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
<p>Copyright © 2002 by Stephen Montgomery-Smith. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Stephen Montgomery-Smith.</p>
