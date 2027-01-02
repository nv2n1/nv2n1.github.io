---
title: "dymaxionmap(6)"
name: "dymaxionmap"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dymaxionmap/"
description: "dymaxionmap – An animation of Buckminster Fuller's unwrapped icosahedral globe."
---

<p>dymaxionmap – An animation of Buckminster Fuller's unwrapped icosahedral globe.</p> <h2>SYNOPSIS</h2>
<pre><code>dymaxionmap [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed ratio] [--no-wander] [--no-roll] [--no-stars] [--no-grid] [--flat] [--satellite] [--image file] [--image2 file] [--frames number] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Buckminster Fuller's map of the Earth projected onto the surface of an unfolded icosahedron. It depicts the Earth's continents as one island, or nearly contiguous land masses.</p>
<p>This screen saver animates the progression of the dusk terminator across the flattened globe. It includes both satellite and flat-colored map imagery, and can load and convert other Equirectangular-projected maps.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds).</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Speed of the animation. 0.5 means half as fast, 2 means twice as fast.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the object should wander around the screen. Default yes.</dd> 
<dt><b>--roll | --no-roll</b></dt> 
<dd>Whether the object should roll randomly. Default yes.</dd> 
<dt><b>--stars | --no-stars</b></dt> 
<dd>Whether to display a star field. Default yes.</dd> 
<dt><b>--grid | --no-grid</b></dt> 
<dd>Whether to overlay a latitude/longitude grid over the map. Default yes.</dd> 
<dt><b>--flat</b></dt> 
<dd>Display a flat-colored map of the Earth. This is the default.</dd> 
<dt><b>--satellite</b></dt> 
<dd>Display a day-time satellite map of the Earth.</dd> 
<dt><b>--image <i>file</i></b></dt> 
<dd>An image to use for the day-time map.</dd> 
<dt><b>--image2 <i>file</i></b></dt> 
<dd>An image to use for the night-time map. The two images can be the same: the night-time one will be darkened.</dd> 
<dt><b>--frames <i>number</i></b></dt> 
<dd>The number of frames in the day/night animation. Default 720. Larger numbers are smoother, but use more memory. The day/night animation happens if <i>image2</i> is set, or if <i>frames</i> is greater than 1.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b>glplanet</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2018 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
<p>&quot;Dymaxion Map&quot; and &quot;The Fuller Projection Map&quot; are trademarks of The Buckminster Fuller Institute.</p>
<p>The original Dymaxion Map image is copyright © 1982 by The Buckminster Fuller Institute. (This program does not use their imagery, only similar trigonometry.)</p>
<p>The Dymaxion Map was covered by now-expired US Patent 2,393,676 (Richard Buckminster Fuller, 1946).</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
