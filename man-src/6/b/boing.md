---
title: "boing(6)"
name: "boing"
section: "6"
letter: "b"
url: "/docs/linux/man/6-boing/"
description: "boing – draws a bouncing ball like the ancient Amiga demo"
---

<p>boing – draws a bouncing ball like the ancient Amiga demo</p> <h2>SYNOPSIS</h2>
<pre><code>boing [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay usecs] [--smooth] [--lighting] [--scanlines] [--speed] [--no-spin] [--angle degrees] [--size ratio] [--parallels n] [--meridians n] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>boing</i> program draws a bouncing checkered ball on a grid.</p>
<p>This is a clone of the first graphics demo for the Amiga 1000, which was written by Dale Luck and RJ Mical during a break at the 1984 Consumer Electronics Show (or so the legend goes.) The boing ball was briefly the official logo of Amiga Inc., until they were bought by Commodore later that year.</p>
<p>With no arguments, this program looks a lot like the original Amiga demo. With &quot;-smooth -lighting&quot;, it looks... less old.</p> <h2>OPTIONS</h2>
<p><i>boing</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between frames of the animation, in microseconds: default 15000.</dd> 
<dt><b>--smooth</b></dt> 
<dd>Draw a smooth sphere instead of a faceted polyhedron.</dd> 
<dt><b>--lighting</b></dt> 
<dd>Do shaded lighting instead of flat colors.</dd> 
<dt><b>--scanlines</b></dt> 
<dd>If the window is large enough, draw horizontal lines to simulate the scanlines on a low resolution monitor.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Change the animation speed; 0.5 to go half as fast, 2.0 to go twice as fast.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Don't rotate the ball.</dd> 
<dt><b>--angle <i>degrees</i></b></dt> 
<dd>The jaunty angle at which the ball sits. Default 15 degrees.</dd> 
<dt><b>--size <i>ratio</i></b></dt> 
<dd>How big the ball is; default 0.5 meaning about half the size of the window.</dd> 
<dt><b>--parallels <i>n</i></b></dt> 
<dd><b>--meridians <i>n</i></b> The pattern of rectangles on the ball. Default 8x16.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Look crummy.</dd> 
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
<p><b>bsod</b>(6x), <b>pong</b>(6x), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>X</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 19-Feb-2005.</p>
