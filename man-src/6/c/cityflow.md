---
title: "cityflow(6)"
name: "cityflow"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cityflow/"
description: "cityflow – waves of boxes."
---

<p>cityflow – waves of boxes.</p> <h2>SYNOPSIS</h2>
<pre><code>cityflow [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--count number] [--wave-speed number] [--wave-radius number] [--waves number] [--skew number] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Waves move across a sea of boxes. The city swells. The walls are closing in.</p> <h2>OPTIONS</h2>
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
<dt><b>--count <i>number</i></b></dt> 
<dd>Boxes.	50 - 4000. Default: 800.</dd> 
<dt><b>--wave-speed <i>number</i></b></dt> 
<dd>Wave speed. 5 - 150. Default: 25.</dd> 
<dt><b>--wave-radius <i>number</i></b></dt> 
<dd>Wave overlap. 5 - 512. Default: 256.</dd> 
<dt><b>--waves <i>number</i></b></dt> 
<dd>Wave complexity. 1 - 20. Default: 6.</dd> 
<dt><b>--skew <i>number</i></b></dt> 
<dd>Skew. 0 - 45.	Default: 12.</dd> 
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
<p>Copyright © 2012 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
