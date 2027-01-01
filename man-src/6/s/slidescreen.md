---
title: "slidescreen(6)"
name: "slidescreen"
section: "6"
letter: "s"
url: "/docs/linux/man/6-slidescreen/"
description: "slidescreen – permute the screen image like an 8-puzzle"
---

<p>slidescreen – permute the screen image like an 8-puzzle</p> <h2>SYNOPSIS</h2>
<pre><code>slidescreen [--display host:display.screen] [--background color] [--grid-size pixels] [--ibw pixels] [--increment pixels] [--delay usecs] [--delay2 usecs] [--duration secs] [--window] [--root] [--window-id number] [--install] [--visual visual] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>slidescreen</i> program takes an image, divides it into a grid, deletes a random square of that grid, and then randomly slides one of the neighbors of this &quot;hole&quot; into the hole (and repeat.)</p>
<p>The image that it manipulates will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</p> <h2>OPTIONS</h2>
<p><i>slidescreen</i> accepts the following options:</p>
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
<dt><b>--grid-size <i>pixels</i></b></dt> 
<dd>The size of the grid cells. Default 70 pixels.</dd> 
<dt><b>--ibw <i>pixels</i></b></dt> 
<dd>The size of the &quot;gutter&quot; between grid cells. Default 4 pixel.</dd> 
<dt><b>--increment <i>pixels</i></b></dt> 
<dd>How many pixels by which a piece should be moved when sliding to a new location. Default 10 pixels.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation of the motion of each segment. Default 50000, which is 0.05 seconds. This is closely related to the <i>--increment</i> parameter.</dd> 
<dt><b>--delay2 <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between the end of the motion of one segment and the beginning of the motion of another. Default 1000000, which is one second.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long to run before loading a new image. Default 120 seconds.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 3-dec-92.</p>
