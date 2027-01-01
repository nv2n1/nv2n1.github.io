---
title: "metaballs(6)"
name: "metaballs"
section: "6"
letter: "m"
url: "/docs/linux/man/6-metaballs/"
description: "MetaBalls – draws 2D metaballs"
---

<p>MetaBalls – draws 2D metaballs</p> <h2>SYNOPSIS</h2>
<pre><code>MetaBalls [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--ncolors number] [--count number] [--delay number] [--cycles number] [--radius number] [--delta number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This hack draws 2D metaballs to the screen by calculating the sum of the colors of all metaballs covering a pixel.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>Number of Colors. Default: 256.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of MetaBalls.	2 - 255. Default: 10.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 5000 (0.005 seconds.).</dd> 
<dt><b>--cycles <i>number</i></b></dt> 
<dd>Duration. 100 - 3000. Default: 1000.</dd> 
<dt><b>--radius <i>number</i></b></dt> 
<dd>MetaBall Radius. 2 - 100. Default: 100.</dd> 
<dt><b>--delta <i>number</i></b></dt> 
<dd>MetaBall Movement. 1 - 20. Default: 3.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> http://demo-effects.sourceforge.net/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2003 by W.P. van Paassen. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>W.P. van Paassen</p>
