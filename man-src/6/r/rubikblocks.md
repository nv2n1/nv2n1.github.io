---
title: "rubikblocks(6)"
name: "rubikblocks"
section: "6"
letter: "r"
url: "/docs/linux/man/6-rubikblocks/"
description: "rubikblocks – animates the Rubik's Mirror Blocks puzzle"
---

<p>rubikblocks – animates the Rubik's Mirror Blocks puzzle</p> <h2>SYNOPSIS</h2>
<pre><code>rubikblocks [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--install] [--delay microseconds] [--texture] [--no-texture] [--mono] [--wireframe] [--spin] [--no-spin] [--wander] [--no-wander] [--randomize] [--no-randomize] [--spinspeed number] [--rotspeed number] [--wanderspeed number] [--wait number] [--cubesize number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This program animates a puzzle called Rubik's Mirror Blocks. The moves are chosen randomly.</p> <h2>OPTIONS</h2>
<p><i>rubikblocks</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How long to pause between frames. Default is 20000, or 0.02 second.</dd> 
<dt><b>--texture</b></dt> 
<dd>Use texture maps. This is the default.</dd> 
<dt><b>--no-texture</b></dt> 
<dd>Use solid colors. Looks a bit weird.</dd> 
<dt><b>--mono</b></dt> 
<dd>Disable both texture maps and colors. Ditto.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Only draw outlines. Outlines of each piece, not only the whole object, are drawn.</dd> 
<dt><b>--spin</b></dt> 
<dd>Spin the whole object around X, Y and Z axes. This is the default.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Do not spin, stay in the same tilt all the time.</dd> 
<dt><b>--wander</b></dt> 
<dd>Move the object around the screen. This is the default.</dd> 
<dt><b>--no-wander</b></dt> 
<dd>Keep the object centered on the screen.</dd> 
<dt><b>--randomize</b></dt> 
<dd>Shuffle the puzzle randomly at startup. This is the default.</dd> 
<dt><b>--no-randomize</b></dt> 
<dd>Do not shuffle at startup, begin at the shape of cube.</dd> 
<dt><b>--spinspeed <i>number</i></b></dt> 
<dd>The relative speed of spinning. Default is 1.0.</dd> 
<dt><b>--rotspeed <i>number</i></b></dt> 
<dd>The relative speed of the moves. Default is 3.0. Setting to ≤ 0.0 makes the object stay at one configuration.</dd> 
<dt><b>--wanderspeed <i>number</i></b></dt> 
<dd>The relative speed of wandering around the screen. Default is 0.02.</dd> 
<dt><b>--wait <i>number</i></b></dt> 
<dd>How long to stay at final position after each move. The meaning of the argument is again relative. Default is 40.0.</dd> 
<dt><b>--cubesize <i>number</i></b></dt> 
<dd>Size of the object. Value of 3.0 fills roughly all the screen.</dd> 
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
<p>Copyright © 2009 by Vasek Potocek. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Vasek Potocek &lt;vasek.potocek@post.cz&gt;, 04-Feb-09.</p>
