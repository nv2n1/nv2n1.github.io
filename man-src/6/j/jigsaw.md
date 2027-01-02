---
title: "jigsaw(6)"
name: "jigsaw"
section: "6"
letter: "j"
url: "/docs/linux/man/6-jigsaw/"
description: "jigsaw – permute an image like a jigsaw puzzle"
---

<p>jigsaw – permute an image like a jigsaw puzzle</p> <h2>SYNOPSIS</h2>
<pre><code>jigsaw [--display host:display.screen] [--delay usecs] [--speed ratio] [--complexity ratio] [--resolution int] [--thickness float] [--no-wobble] [--fps] [--visual visual] [--window] [--root] [--window-id number]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>jigsaw</i> program loads an image, carves it up into a jigsaw puzzle, shuffles it, and then solves it.</p>
<p>The image that it manipulates will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</p> <h2>OPTIONS</h2>
<p><i>jigsaw</i> accepts the following options:</p>
<dl> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How long to wait between animation frames; default 20000.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Less than 1 for slower, greater than 1 for faster. Default 1.</dd> 
<dt><b>--complexity <i>ratio</i></b></dt> 
<dd>Less than 1 for simpler puzzles (fewer pieces), greater than 1 for more complex puzzles (more pieces). Default 1.</dd> 
<dt><b>--resolution <i>ratio</i></b></dt> 
<dd>Smoothness of the edges of the pieces. Less than 1 for rougher pieces (fewer polygons), greater than 1 for more smoother pieces (more polygons). Default 1.</dd> 
<dt><b>--thickness <i>float</i></b></dt> 
<dd>Thickness of the puzzle pieces (relative to their width). Default 0.06.</dd> 
<dt><b>--no-wobble</b></dt> 
<dd>Keep the display stationary instead of very slowly wobbling back and forth.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, polygon count, and CPU load.</dd> 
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
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 25-Nov-97.</p>
