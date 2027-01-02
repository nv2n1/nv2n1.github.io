---
title: "splitflap(6)"
name: "splitflap"
section: "6"
letter: "s"
url: "/docs/linux/man/6-splitflap/"
description: "splitflap – a simulation of a split-flap electromechanical display."
---

<p>splitflap – a simulation of a split-flap electromechanical display.</p> <h2>SYNOPSIS</h2>
<pre><code>splitflap [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay microseconds] [--speed float] [--width columns] [--height rows] [--mode text | clock12 | clock24] [--no-wander] [--spin axes] [--no-spin] [--front] [--no-front] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Simulates a split-flap display, an old style of electromechanical sign as seen in airports and train stations, and commonly used in alarm clocks in the 1960s and 1970s.</p> <h2>OPTIONS</h2>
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
<dt><b>--width <i>number</i></b></dt> 
<dd>Columns of the display. Default: 22.</dd> 
<dt><b>--height <i>number</i></b></dt> 
<dd>Rows of the display. Default: 8.</dd> 
<dt><b>--mode clock12</b></dt> 
<dd>Display a 12-hour clock.</dd> 
<dt><b>--mode clock24</b></dt> 
<dd>Display a 24-hour clock.</dd> 
<dt><b>--front | --no-front</b></dt> 
<dd>When spinning, never spin all the way around or upside down: always face mostly forward so that the text is easily readable. This is the default.</dd> 
<dt><b>--no-front</b></dt> 
<dd>Allow spins to go all the way around or upside down.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the object should wander around the screen.</dd> 
<dt><b>--spin</b></dt> 
<dd>Which axes around which the text should spin. The default is &quot;XYZ&quot;, meaning rotate it freely in space. &quot;<b>--spin Z</b>&quot; would rotate the text in the plane of the screen while not rotating it into or out of the screen; etc.</dd> 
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
<p>Copyright © 2015 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
