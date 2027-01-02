---
title: "pulsar(6)"
name: "pulsar"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pulsar/"
description: "pulsar – intersecting planes, alpha blending, fog, and textures."
---

<p>pulsar – intersecting planes, alpha blending, fog, and textures.</p> <h2>SYNOPSIS</h2>
<pre><code>pulsar [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--no-light] [--wire] [--delay number] [--quads number] [--image file] [--light] [--fog] [--texture] [--mipmap] [--no-blend] [--antialias] [--texture_quality] [--do_depth] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws some intersecting planes, making use of alpha blending, fog, textures, and mipmaps, plus a ``frames per second'' meter so that you can tell how fast your graphics card is... Requires OpenGL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--light | --no-light</b></dt> 
<dd>Use Flat Coloring.</dd> 
<dt><b>--wire</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
<dt><b>--image <i>file</i></b></dt> 
<dd>The texture map to use.</dd> 
<dt><b>--quads <i>number</i></b></dt> 
<dd>Quad Count. 1 - 50. Default: 5.</dd> 
<dt><b>--light | --no-light</b></dt> 
<dd>Whether to enable lighting.</dd> 
<dt><b>--fog | --no-fog</b></dt> 
<dd>Whether to enable fog.</dd> 
<dt><b>--texture | --no-texture</b></dt> 
<dd>Whether to enable texturing.</dd> 
<dt><b>--mipmap | --no-mipmap</b></dt> 
<dd>Whether to enable texture mipmaps.</dd> 
<dt><b>--blend | --no-blend</b></dt> 
<dd>Whether to enable blending.</dd> 
<dt><b>--antialias | --no-antialias</b></dt> 
<dd>Whether to anti-alias lines.</dd> 
<dt><b>--texture_quality | --no-texture_quality</b></dt> 
<dd>Whether to enable texture filtering.</dd> 
<dt><b>--do_depth | --no-do_depth</b></dt> 
<dd>Whether to enable depth buffer.</dd> 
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
<p>Copyright © 2002 by David Konerding. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>David Konerding.</p>
