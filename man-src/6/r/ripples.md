---
title: "ripples(6)"
name: "ripples"
section: "6"
letter: "r"
url: "/docs/linux/man/6-ripples/"
description: "ripples – interference patterns."
---

<p>ripples – interference patterns.</p> <h2>SYNOPSIS</h2>
<pre><code>ripples [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--duration secs] [--rate number] [--fluidity number] [--light number] [--water] [--stir] [--oily] [--grayscale] [--colors number] [--no-shm] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This draws rippling interference patterns like splashing water. With the -water option, it manipulates your desktop image to look like something is dripping into it.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 50000 (0.05 seconds.).</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long to run before loading a new image. Default 120 seconds.</dd> 
<dt><b>--rate <i>number</i></b></dt> 
<dd>Drizzle. 1 - 100. Default: 5.</dd> 
<dt><b>--fluidity <i>number</i></b></dt> 
<dd>Small Drops. 0 - 16. Default: 6.</dd> 
<dt><b>--light <i>number</i></b></dt> 
<dd>Lighting Effect. 0 - 8. Default: 0.</dd> 
<dt><b>--water | --no-water</b></dt> 
<dd>Grab Screen Image. Boolean.</dd> 
<dt><b>--stir | --no-stir</b></dt> 
<dd>Moving Splashes. Boolean.</dd> 
<dt><b>--oily | --no-oily</b></dt> 
<dd>Psychedelic Colors. Boolean.</dd> 
<dt><b>--grayscale</b></dt> 
<dd>Convert the screen image to grayscale. Ignored if we don't grab the screen image or if our screen doesn't have enough color depth.</dd> 
<dt><b>--colors <i>number</i></b></dt> 
<dd>Colors Two. Default: 200.</dd> 
<dt><b>--shm | --no-shm</b></dt> 
<dd>Use Shared Memory. Boolean.</dd> 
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
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Tom Hammersley. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Tom Hammersley.</p>
