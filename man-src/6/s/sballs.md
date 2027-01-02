---
title: "sballs(6)"
name: "sballs"
section: "6"
letter: "s"
url: "/docs/linux/man/6-sballs/"
description: "sballs – draws balls spinning like crazy in GL"
---

<p>sballs – draws balls spinning like crazy in GL</p> <h2>SYNOPSIS</h2>
<pre><code>sballs [--display host:display.screen] [--window] [--root] [--window-id number] [--visual visual] [--delay microseconds] [--object object_number] [--cycles sphere_speed] [--size viewport_size] [--texture] [--no-texture] [--wireframe] [--no-wireframe] [--trackmouse] [--no-trackmouse] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sballs</i> program draws an animation of balls spinning like crazy in GL.</p> <h2>OPTIONS</h2>
<p><i>sballs</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--object <i>object_number</i><i></i></b></dt> 
<dd>Specify how the spheres are grouped (forming an object). Objects are:</dd> 
<dt><b>1</b></dt> 
<dd>tetrahedron</dd> 
<dt><b>2</b></dt> 
<dd>cube. This is the default.</dd> 
<dt><b>3</b></dt> 
<dd>octahedron</dd> 
<dt><b>4</b></dt> 
<dd>dodecahedron</dd> 
<dt><b>5</b></dt> 
<dd>icosahedron</dd> 
<dt><b>6</b></dt> 
<dd>plane</dd> 
<dt><b>7</b></dt> 
<dd>pyramid</dd> 
<dt><b>8</b></dt> 
<dd>star</dd> 
<dt><b>--size <i>viewport_size</i><i></i></b></dt> 
<dd>Viewport of GL scene is specified size if greater than 32 and less than screensize. Default value is 0, meaning full screensize.</dd> 
<dt><b>--texture</b></dt> 
<dd>Show a textured background and spheres. This is the default.</dd> 
<dt><b>--no-texture</b></dt> 
<dd>Disables texturing the animation.</dd> 
<dt><b>--trackmouse</b></dt> 
<dd>Let the mouse be a joystick to change the view of the animation. This implies <i>--no-wander.</i></dd> 
<dt><b>--no-trackmouse</b></dt> 
<dd>Disables mouse tracking. This is the default.</dd> 
<dt><b>--wire</b></dt> 
<dd>Draw a wireframe rendition of the spheres.</dd>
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
<p>Copyright © 2001 by Eric Lassauge. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Mustata Bogdan (LoneRunner) &lt;lonerunner@planetquake.com&gt; <br/> Eric Lassauge &lt;lassauge@users.sourceforge.net&gt;</p>
