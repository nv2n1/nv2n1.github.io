---
title: "truchet(6)"
name: "truchet"
section: "6"
letter: "t"
url: "/docs/linux/man/6-truchet/"
description: "truchet – draws curved or angular Truchet patterns"
---

<p>truchet – draws curved or angular Truchet patterns</p> <h2>SYNOPSIS</h2>
<p>truchet [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--delay milliseconds] [--min-width integer] [--min-height integer] [--max-width integer] [--max-height integer] [--max-linewidth integer] [--min-linewidth integer] [--erase] [--no-erase] [--erase-count integer] [--square] [--not-square] [--curves] [--no-curves] [--angle] [--no-angles] [--scroll] [--scroll-overlap integer] [--anim-delay integer] [--anim-step-size integer]</p><p>[--fps]</p><h2>DESCRIPTION</h2>
<p>The <i>truchet</i> program draws arc and line based Truchet patterns.</p> <h2>OPTIONS</h2>
<p><i>truchet</i> accepts the following options:</p>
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
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.  </dd> 
<dt><b>--delay <i>milliseconds</i></b></dt> 
<dd>How long to wait between drawing each screenful. Default is 1 seconds.  </dd> 
<dt><b>--min-width <i>integer</i></b></dt> 
<dd>The minimum width in pixels of each square. Default is 40.  </dd> 
<dt><b>--min-height <i>integer</i></b></dt> 
<dd>The minimum height in pixels of each square. Default is 40.  </dd> 
<dt><b>--max-width <i>integer</i></b></dt> 
<dd>The maximum width in pixels of each square. Default is 150.  </dd> 
<dt><b>--max-height <i>integer</i></b></dt> 
<dd>The maximum height in pixels of each square. Default is 150.  </dd> 
<dt><b>--max-linewidth <i>integer</i></b></dt> 
<dd>The maximum width of the lines used to draw. Default is 25.  </dd> 
<dt><b>--min-linewidth <i>integer</i></b></dt> 
<dd>The minimum width of the lines used to draw. Default is 2.  </dd> 
<dt><b>--erase</b></dt> 
 
<dt><b>--no-erase</b></dt> 
<dd>Whether to clear the screen after each screenful is drawn. Default is True (erase).  </dd> 
<dt><b>--erase-count <i>integer</i></b></dt> 
<dd>The number of screenfuls to draw before erasing. Default is 25.  </dd> 
<dt><b>--square</b></dt> 
 
<dt><b>--not-square</b></dt> 
<dd>Whether to force the tiles to be square. Default is True (square).  </dd> 
<dt><b>--curves</b></dt> 
 
<dt><b>--no-curves</b></dt> 
<dd>Whether to draw the arc based Truchet pattern. Default is True (curves).  </dd> 
<dt><b>--angles</b></dt> 
 
<dt><b>--no-angles</b></dt> 
<dd>Whether or not to draw the line based Truchet pattern. Default is True (angles)  </dd> 
<dt><b>--scroll</b></dt> 
<dd>Use the scroll mode. Default is False.  </dd> 
<dt><b>--scroll-overlap</b></dt> 
<dd>The amount to scroll from one side to another. Default is 400.  </dd> 
<dt><b>--anim-delay</b></dt> 
<dd>The time to pause between each animation step. Default is 100.  </dd> 
<dt><b>--anim-step-size</b></dt> 
<dd>The amount of steps to skip between each animation step. Default is 3.   </dd> 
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
<p>Copyright © 1998 by Adrian Likins.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Adrian Likins, 1998.</p>
