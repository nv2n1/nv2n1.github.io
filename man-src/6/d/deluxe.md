---
title: "deluxe(6)"
name: "deluxe"
section: "6"
letter: "d"
url: "/docs/linux/man/6-deluxe/"
description: "deluxe – pulsing sequence of stars, circles, and lines."
---

<p>deluxe – pulsing sequence of stars, circles, and lines.</p> <h2>SYNOPSIS</h2>
<pre><code>deluxe [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--thickness number] [--count number] [--ncolors number] [--transparent] [--no-db] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This draws a pulsing sequence of stars, circles, and lines.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 5000 (0.01 seconds.).</dd> 
<dt><b>--thickness <i>number</i></b></dt> 
<dd>Thickness of lines. Default: 50.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of objects. Default: 5.</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>Number of colors. Default: 20.</dd> 
<dt><b>--transparent | --no-transparent</b></dt> 
<dd>Whether to use transparency.</dd> 
<dt><b>--db | --no-db</b></dt> 
<dd>Whether to double buffer.</dd> 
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
<p>Copyright © 2002 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
