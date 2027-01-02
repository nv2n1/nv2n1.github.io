---
title: "providence(6)"
name: "providence"
section: "6"
letter: "p"
url: "/docs/linux/man/6-providence/"
description: "providence – eye in glory screenhack"
---

<p>providence – eye in glory screenhack</p> <h2>SYNOPSIS</h2>
<pre><code>providence [--display host:display.screen] [--window] [--root] [--window-id number]
[--install] [--visual visual] [--delay microseconds] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>providence</i> code displays an eye, shrouded in glory, set upon the base of a pyramid.</p> <h2>OPTIONS</h2>
<p><i>providence</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--eye</b></dt> 
<dd>Draw an eye/$.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Render in wireframe (with hidden line removal) instead of as textured solids.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 by Blair Tennessy. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Blair Tennessy &lt;tennessy@cs.ubc.ca&gt;, 11-May-2004.</p>
