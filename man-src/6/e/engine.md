---
title: "engine(6)"
name: "engine"
section: "6"
letter: "e"
url: "/docs/linux/man/6-engine/"
description: "engine – draws a 3D four-stroke engine."
---

<p>engine – draws a 3D four-stroke engine.</p> <h2>SYNOPSIS</h2>
<pre><code>engine [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--engine name] [--delay number] [--no-move] [--no-spin] [--no-title] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a simple four-stroke engine that floats around the screen.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--engine <i>name</i></b></dt> 
<dd>What kind of engine to draw. Default: random. Known models are: &quot;Honda Insight&quot; (3), &quot;BMW M3&quot; (4), &quot;VW Beetle&quot; (flat 4), &quot;Audi Quattro&quot; (5), &quot;BMW M5&quot; (6), &quot;Subaru XT&quot; (V6), &quot;Porsche 911&quot; (flat 6), &quot;Corvette Z06&quot; (V8), &quot;Dodge Viper&quot; (V10), and &quot;Jaguar XKE&quot; (V12).</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
<dt><b>--move | --no-move</b></dt> 
<dd>Whether the object should wander around the screen.</dd> 
<dt><b>--spin | --no-spin</b></dt> 
<dd>Whether the object should spin.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--title | --no-title</b></dt> 
<dd>Whether to display the name of the engine being rendered.</dd>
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
<p>Copyright © 2002 by Ben Buxton. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Ben Buxton.</p>
