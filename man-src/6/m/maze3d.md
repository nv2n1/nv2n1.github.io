---
title: "maze3d(6)"
name: "maze3d"
section: "6"
letter: "m"
url: "/docs/linux/man/6-maze3d/"
description: "maze3d – A 3D maze."
---

<p>maze3d – A 3D maze.</p> <h2>SYNOPSIS</h2>
<pre><code>maze3d [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--speed float] [--delay number] [--fps] [--rows number] [--columns number] [--overlay] [--wall-texture texture] [--floor-texture texture] [--ceiling-texture texture] [--drop-acid] [--drop-acid-walls] [--drop-acid-floor] [--drop-acid-ceiling] [--inverters number] [--rats number]</code></pre><h2>DESCRIPTION</h2>
<p>A recreation of the 3D Maze screensaver from Windows 95.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed of the dungeon crawl. 2 is twice as fast, 0.5 is half as fast.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds).</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd> 
<dt><b>--rows <i>number</i></b></dt> 
<dd>The number of rows in the maze. Default: 12.</dd> 
<dt><b>--columns <i>number</i></b></dt> 
<dd>The number of columns in the maze. Default: 12.</dd> 
<dt><b>--overlay</b></dt> 
<dd>Overlays a minimap of the maze on the screen.</dd> 
<dt><b>--wall-texture <i>texture</i></b></dt> 
<dd>Sets the wall texture. <i>texture</i> can be a path to an image file, or it can be one of the built-in textures (see TEXTURES below).</dd> 
<dt><b>--floor-texture <i>texture</i></b></dt> 
<dd>Sets the floor texture. <i>texture</i> can be a path to an image file, or it can be one of the built-in textures (see TEXTURES below).</dd> 
<dt><b>--ceiling-texture <i>texture</i></b></dt> 
<dd>Sets the ceiling texture. <i>texture</i> can be a path to an image file, or it can be one of the built-in textures (see TEXTURES below).</dd> 
<dt><b>--drop-acid-walls</b></dt> 
<dd>Continuously shifts the hue of the wall texture. (This looks like an LSD trip, hence the name.)</dd> 
<dt><b>--drop-acid-floor</b></dt> 
<dd>Continuously shifts the hue of the floor texture.</dd> 
<dt><b>--drop-acid-ceiling</b></dt> 
<dd>Continuously shifts the hue of the ceiling texture.</dd> 
<dt><b>--drop-acid</b></dt> 
<dd>Turns on all three.</dd> 
<dt><b>--inverters <i>number</i></b></dt> 
<dd>Sets the number of inverters (the spinny grey things that flip the camera upside-down) in the maze. Default: 10.</dd> 
<dt><b>--rats <i>number</i></b></dt> 
<dd>Sets the number of rats, or rather &quot;Bobs&quot;, in the maze. Default: 1.</dd>
</dl> <h2>TEXTURES</h2>
<p>The wall, ceiling, and floor textures can be set to one of the following:</p>
<dl> 
<dt><b>brick-wall</b></dt> 
<dd>A brick wall. This is the default wall texture.</dd> 
<dt><b>wood-floor</b></dt> 
<dd>A wooden floor. This is the default floor texture.</dd> 
<dt><b>ceiling-tiles</b></dt> 
<dd>Ceiling tiles. This is the default ceiling texture.</dd> 
<dt>You can also specify a path to an image file, instead of using one of the built-in textures.</dt> 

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
<p>Copyright © 2018 by sudoer@riseup.net. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
