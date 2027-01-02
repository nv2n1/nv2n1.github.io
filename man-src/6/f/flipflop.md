---
title: "flipflop(6)"
name: "flipflop"
section: "6"
letter: "f"
url: "/docs/linux/man/6-flipflop/"
description: "flipflop – draws a grid of 3D squares that change positions"
---

<p>flipflop – draws a grid of 3D squares that change positions</p> <h2>SYNOPSIS</h2>
<pre><code>flipflop [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--count number | --free number] [--size number] [--size-x number] [--size-y number] [--spin number] [--mode sticks | tiles] [--delay number] [--wireframe] [--fps] [--texture]</code></pre><h2>DESCRIPTION</h2>
<p>Flipflop draws a grid of 3D colored tiles that change positions with each other.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of tiles on the board. A value of &quot;0&quot; means &quot;default&quot;. The default number of tiles depends on the size of the board and the mode: 95% of total tiles for &quot;tiles&quot; mode and 80% of total sticks for &quot;sticks&quot; mode (e.g. 76 tiles or 64 sticks for a 9x9 board).</dd> 
<dt><b>--free <i>number</i></b></dt> 
<dd>Number of tiles missing from the board. See -count.</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Number of tiles on each side of the board. Takes precedence over -size-x and -size-y. Default: 9.</dd> 
<dt><b>--size-x <i>number</i></b></dt> 
<dd>Width (in tiles) of the board. Default: 9.</dd> 
<dt><b>--size-y <i>number</i></b></dt> 
<dd>Length (in tiles) of the board. Default: 9.</dd> 
<dt><b>--spin <i>number</i></b></dt> 
<dd>Angular velocity for the rotation of the board.</dd> 
<dt><b>--mode sticks</b></dt> 
<dd>Draw hopping sticks instead of flipping tiles.</dd> 
<dt><b>--mode tiles</b></dt> 
<dd>Draw flipping tiles. This is the default.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Only draw outlines.</dd> 
<dt><b>--texture | --no-texture</b></dt> 
<dd>Whether to texture the tiles with a screen grab or an image.</dd>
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
<p>Copyright © 2003 by Kevin Ogden. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Kevin Ogden &lt;kogden1@hotmail.com&gt;. Some additional code by Sergio Gutierrez &lt;sergut@gmail.com&gt;.</p>
