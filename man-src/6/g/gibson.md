---
title: "gibson(6)"
name: "gibson"
section: "6"
letter: "g"
url: "/docs/linux/man/6-gibson/"
description: "gibson – Hacking the Gibson screen saver."
---

<p>gibson – Hacking the Gibson screen saver.</p> <h2>SYNOPSIS</h2>
<pre><code>gibson [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed number] [--grid-width number] [--grid-depth number] [--grid-height number] [--grid-spacing number] [--columns number] [--no-texture] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Hacking the Gibson, as per the 1995 classic film, <i>HACKERS</i>.</p>
<p>&quot;Hackers penetrate and ravage delicate public and privately owned computer systems, infecting them with viruses, and stealing materials for their own ends. These people, they are terrorists.&quot;</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Animation speed. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--grid-width <i>number</i></b></dt> 
<dd>Number of towers across. 1 - 20. Default: 10.</dd> 
<dt><b>--grid-depth <i>number</i></b></dt> 
<dd>Number of towers deep. 1 - 20. Default: 10.</dd> 
<dt><b>--grid-height <i>number</i></b></dt> 
<dd>Height of the towers. 1 - 20. Default: 7.</dd> 
<dt><b>--grid-spacing <i>number</i></b></dt> 
<dd>Space between towers.	1 - 5.	Default: 2.0.</dd> 
<dt><b>--columns <i>number</i></b></dt> 
<dd>Columns of text on the towers. 1 - 20.	Default: 6.</dd> 
<dt><b>--texture | --no-texture</b></dt> 
<dd>Whether to draw text. Default true.</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--fps | --no-fps</b></dt> 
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
<p>Copyright © 2020 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
