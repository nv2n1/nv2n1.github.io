---
title: "beats(6)"
name: "beats"
section: "6"
letter: "b"
url: "/docs/linux/man/6-beats/"
description: "beats – create offset beating figures"
---

<p>beats – create offset beating figures</p> <h2>SYNOPSIS</h2>
<pre><code>beats [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--count number] [--cycle number] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>beats</i> program draws balls that move around at a slightly different rate from each other, creating interesting chaotic and ordered beating patterns. Each cycle / pattern is created such that it finishes as a single line of balls at the top of the screen, so that the patterns can smoothly transition between each other.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds.).</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of balls. Default: 30.</dd> 
<dt><b>--cycle <i>number</i></b></dt> 
<dd>Cycle type to use (Default: -1): <br/> -1 - pseudo-random based on current time <br/> 0 - clockwise <br/> 1 - rain dance <br/> 2 - metronome <br/> 3 - galaxy</dd> 
<dt><b>--tick | --no-tick</b></dt> 
<dd>Add a tick for 'clockwise' and 'galaxy' patterns.</dd> 
<dt><b>--blur | --no-blur</b></dt> 
<dd>Add motion blur to the ball movement.</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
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
<p>Copyright © 2020 by David Eccles. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>David Eccles (gringer) &lt;hacking@gringene.org&gt;, 2020-Feb-04.</p>
