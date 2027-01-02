---
title: "cube21(6)"
name: "cube21"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cube21/"
description: "cube21 – animates the Cube 21 puzzle"
---

<p>cube21 – animates the Cube 21 puzzle</p> <h2>SYNOPSIS</h2>
<pre><code>cube21 [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--install] [--delay microseconds] [--texture] [--no-texture] [--mono] [--wireframe] [--spin] [--no-spin] [--wander] [--no-wander] [--randomize] [--no-randomize] [--spinspeed number] [--rotspeed number] [--wanderspeed number] [--wait number] [--cubesize number] [--colormode arg] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This program animates a puzzle known as Cube 21 or Square-1. Its moves are chosen randomly.</p>
<p>Cube 21 is a Rubik-like puzzle invented in 1992. Its specialities are that it can change its shape and even the number of possible moves. It can have more than 200 different shapes and the total number of configurations (assuming colors) is several tens of billions.</p> <h2>OPTIONS</h2>
<p><i>cube21</i> accepts the following options:</p>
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
<dd>Use solid colors.</dd> 
<dt><b>--mono</b></dt> 
<dd>Disable both texture maps and colors.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Only draw outlines. Outlines of all pieces, not only the whole object, are drawn.</dd> 
<dt><b>--spin</b></dt> 
<dd>Spin the whole object around X, Y and Z axes. This is the default.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Do not spin, showing the same three faces all the time.</dd> 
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
<dd>The relative speed of wandering around the screen. Default is 1.0.</dd> 
<dt><b>--wait <i>number</i></b></dt> 
<dd>How long to stay at ending position after each move. The meaning of the argument is again relative. Default is 40.0.</dd> 
<dt><b>--cubesize <i>number</i></b></dt> 
<dd>Size of the object. Value of 3.0 fills roughly all the screen (its height). Default is 0.7.</dd> 
<dt><b>--colormode <i>argument</i></b></dt> 
<dd>How many and which colors should the object have. The colors are put on the piece faces so that the puzzle is solvable. The inner faces are not influenced.</dd>
</dl> <dl> 
<dt><b>se</b> or <b>silver</b></dt> 
<dd>Simulate the &quot;Silver Edition&quot; - white and one random color.</dd> 
<dt><b>2</b> or <b>two</b></dt> 
<dd>Two random colors.</dd> 
<dt><b>ce</b> or <b>classic</b></dt> 
<dd>Simulate the &quot;Classic Edition&quot; - white, yellow, orange, red, green and blue.</dd> 
<dt><b>6</b> or <b>six</b></dt> 
<dd>Six random colors.</dd> 
<dt><b>1</b> or <b>random</b> or <b>rnd</b></dt> 
<dd>One random color.</dd> 
<dt>Anything else</dt> 
<dd>All faces white.</dd>
</dl> <dl> 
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
<p>Copyright © 2005 by Vaclav Potocek. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Vaclav (Vasek) Potocek &lt;vasek.potocek@post.cz&gt;, 30-Aug-05.</p>
