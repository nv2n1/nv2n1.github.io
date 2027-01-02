---
title: "glsnake(6)"
name: "glsnake"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glsnake/"
description: "glsnake – OpenGL enhanced Rubik's Snake cyclewaster."
---

<p>glsnake – OpenGL enhanced Rubik's Snake cyclewaster.</p> <h2>SYNOPSIS</h2>
<pre><code>glsnake [--display host:display.screen] [--window] [--root] [--window-id number] [--visual visual] [--delay microseconds] [--fps] [--wireframe] [--altcolour] [--angvel angular] [--explode distance] [--statictime milliseconds] [--yangvel angle] [--zangvel angle]</code></pre><h2>DESCRIPTION</h2>
<p><b>glsnake</b> is an imitation of Rubiks´ Snake, using OpenGL.</p> <h2>OPTIONS</h2>
<p><i>glsnake</i> accepts the following options:</p>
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
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Display the snake in wireframe mode, rather than the default solid mode.</dd> 
<dt><b>--altcolour</b></dt> 
<dd>Use the alternate colour scheme for the snake. Shape identification using colour will be disabled.</dd> 
<dt><b>-angvel <i>angular</i></b></dt> 
<dd>Change the speed at which the snake morphs to a new shape.</dd> 
<dt><b>-explode <i>distance</i></b></dt> 
<dd>Change the distance between the nodes of a snake.</dd> 
<dt><b>--statictime <i>milliseconds</i></b></dt> 
<dd>Change the time between morphs.</dd> 
<dt><b>--yangvel <i>angle</i></b></dt> 
<dd>Change the angle of rotation around the Y axis per frame.</dd> 
<dt><b>--zangvel <i>angle</i></b></dt> 
<dd>Change the angle of rotation around the Z axis per frame.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://spacepants.org/src/glsnake/</p> <h2>BUGS</h2>
<p>The snake will happily intersect itself while morphing (this is not a bug).</p>
<p>The rotation/camera position sucks.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001, 2002 by Jamie Wilkinson, Andrew Bennetts, and Peter Aylett.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Jamie Wilkinson &lt;jaq@spacepants.org&gt;, Andrew Bennetts &lt;andrew@puzzling.org&gt;, and Peter Aylett &lt;peter@ylett.com&gt;. Ported to XScreenSaver by Jamie Wilkinson.</p>
