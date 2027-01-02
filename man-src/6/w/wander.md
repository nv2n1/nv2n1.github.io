---
title: "wander(6)"
name: "wander"
section: "6"
letter: "w"
url: "/docs/linux/man/6-wander/"
description: "wander – colorful random-walk."
---

<p>wander – colorful random-walk.</p> <h2>SYNOPSIS</h2>
<pre><code>wander [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--density number] [--reset number] [--length number] [--delay number] [--circles] [--size number] [--advance number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a colorful random-walk, in various forms.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--density <i>number</i></b></dt> 
<dd>Density. 1 - 30. Default: 2.</dd> 
<dt><b>--reset <i>number</i></b></dt> 
<dd>Number of frames before resetting. Default: 2500000.</dd> 
<dt><b>--length <i>number</i></b></dt> 
<dd>Number of iterations.	Default: 25000.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Sustain. 0 - 60. Default: 1.</dd> 
<dt><b>--circles | --no-circles</b></dt> 
<dd>Whether to draw spots.</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Size. 0 - 100. Default: 1.</dd> 
<dt><b>--advance <i>number</i></b></dt> 
<dd>Color Contrast. 1 - 100. Default: 1.</dd> 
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
<p>Copyright © 2002 by Rick Campbell. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Rick Campbell.</p>
