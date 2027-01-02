---
title: "twang(6)"
name: "twang"
section: "6"
letter: "t"
url: "/docs/linux/man/6-twang/"
description: "twang – pluck pieces of the screen"
---

<p>twang – pluck pieces of the screen</p> <h2>SYNOPSIS</h2>
<pre><code>twang [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number] [--mono] [--install] [--visual visual] [--shm] [--no-shm] [--delay usecs] [--duration secs] [--border-color color] [--border-width integer] [--event-chance fraction] [--friction fraction] [--springiness fraction] [--tile-size integer] [--transference fraction] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p><i>Twang</i> divides the screen into equal-sized tiles, and then plucks them in various ways. Tiles are affected by their neighbors, so waves of motion flow through the grid. This manpage describes v1.3 of the program.</p> <h2>OPTIONS</h2>
<p><i>twang</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--shm</b></dt> 
 
<dt><b>--no-shm</b></dt> 
<dd>Use the shared memory extension (or not, respectively), if available. This may speed things up a bit, but probably won't make that much difference. If available, defaults to true, resource <i>useSHM</i>.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>The interframe delay, in microseconds. Defaults to 10000, resource <i>delay</i>.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long to run before loading a new image. Default 120 seconds.</dd> 
<dt><b>--border-color <i>color</i></b></dt> 
<dd>Color of the border surrounding each tile. Defaults to blue, resource <i>borderColor</i>.</dd> 
<dt><b>--border-width <i>integer</i></b></dt> 
<dd>Width of the border surrounding each tile. Defaults to 3, resource <i>borderWidth</i>.</dd> 
<dt><b>--event-chance <i>fraction</i></b></dt> 
<dd>The chance, per iteration, for an event to occur (such as tweaking the orientation of a tile), in the range 0..1. Defaults to 0.01, resource <i>eventChance</i>.</dd> 
<dt><b>--friction <i>fraction</i></b></dt> 
<dd>How much friction there is in the system, in the range 0..1. This is the amount by which velocities are damped per iteration. Defaults to 0.05, resource <i>friction</i>.</dd> 
<dt><b>--springiness <i>fraction</i></b></dt> 
<dd>How springy the tiles are, in the range 0..1. This is the fraction of an orientation that gets turned into a velocity towards the center (resting point). Defaults to 0.1, resource <i>springiness</i>.</dd> 
<dt><b>--tile-size <i>integer</i></b></dt> 
<dd>Size (width and height) of each tile, not including the outer edge of the border. Defaults to 120, resource <i>tileSize</i>.</dd> 
<dt><b>--transference <i>fraction</i></b></dt> 
<dd>How much a tile's neighbors affect it, in the range 0..1. This is the fraction of an orientation of a neighbor that gets turned into a velocity in the same direction Defaults to 0.025, resource <i>transference</i>.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>X RESOURCES</h2>
<p>There are resource equivalents for each option, noted above.</p> <h2>BUGS</h2>
<p><i>twang</i> should have more interesting events.</p>
<dl> 
<dt>Ways of speeding it up need to be investigated. It's kinda sluggish,</dt> 
<dd>especially on hugeass displays.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Dan Bornstein. All rights reserved.</p>
<p>Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Dan Bornstein &lt;danfuzz@milk.com&gt;.</p>
