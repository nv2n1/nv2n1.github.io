---
title: "drift(6)"
name: "drift"
section: "6"
letter: "d"
url: "/docs/linux/man/6-drift/"
description: "drift – draws drifting recursive fractal cosmic flames"
---

<p>drift – draws drifting recursive fractal cosmic flames</p> <h2>SYNOPSIS</h2>
<p>drift [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--ncolors integer] [--delay microseconds] [--count integer] [--grow] [--no-grow] [--liss] [--no-liss]</p><p>[--fps]</p><h2>DESCRIPTION</h2>
<p>The <i>drift</i> program draws drifting recursive fractal cosmic flames</p> <h2>OPTIONS</h2>
<p><i>drift</i> accepts the following options:</p>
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
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--ncolors <i>integer</i></b></dt> 
<dd>How many colors should be used (if possible). Default 200. The colors used cycle through the hue, making N stops around the color wheel.</dd> 
<dt><b>--count <i>integer</i></b></dt> 
 
<dt><b>--grow</b></dt> 
 
<dt><b>--no-grow</b></dt> 
<dd>Whether fractals should grow; otherwise, they are animated.  </dd> 
<dt><b>--liss</b></dt> 
 
<dt><b>--no-liss</b></dt> 
<dd>Whether we should use lissajous figures to get points.  </dd> 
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
<p><b>flame</b>(6x), <b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xlock/">xlock</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1991, 1995 by Scott Draves.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Scott Draves &lt;spot@cs.cmu.edu&gt;, 06-Jun-91, 01-Jun-95.</p>
<p>Ability to run standalone or with <i>xscreensaver</i> added by Jamie Zawinski &lt;jwz@jwz.org&gt;, 10-May-97.</p>
