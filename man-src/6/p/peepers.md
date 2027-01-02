---
title: "peepers(6)"
name: "peepers"
section: "6"
letter: "p"
url: "/docs/linux/man/6-peepers/"
description: "peepers – floating eyeballs."
---

<p>peepers – floating eyeballs.</p> <h2>SYNOPSIS</h2>
<pre><code>peepers [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed number] [--count number] [--mode bounce | scroll | random] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Eyeballs. They float. They bounce. They stare at your cursor.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Animation speed. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of eyes. 0 means random.</dd> 
<dt><b>--mode bounce</b></dt> 
<dd>The eyeballs bounce onto the screen from the bottom. Like a cow.</dd> 
<dt><b>--mode scroll</b></dt> 
<dd>The eyeballs scroll in from the left and right.</dd> 
<dt><b>--mode xeyes</b></dt> 
<dd>The eyeballs remain stationary, but always turn to stare at the mouse pointer, wherever it happens to be on the screen. Perhaps best used in conjunction with <i>--count 2</i>.</dd> 
<dt><b>--mode beholder</b></dt> 
<dd>Render a ball made of eyeballs, all looking at you. Valid <i>--count</i> values are 20, 80, 320 or 1280.</dd> 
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
<p>Copyright © 2018 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
