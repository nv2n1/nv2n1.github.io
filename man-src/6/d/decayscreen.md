---
title: "decayscreen(6)"
name: "decayscreen"
section: "6"
letter: "d"
url: "/docs/linux/man/6-decayscreen/"
description: "decayscreen – make a screen meltdown."
---

<p>decayscreen – make a screen meltdown.</p> <h2>SYNOPSIS</h2>
<pre><code>decayscreen [--display host:display.screen] [--window] [--root] [--window-id number] [--mono] [--install] [--visual visual] [--delay usecs] [--duration secs] [--mode mode] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>decayscreen</i> program creates a melting effect by randomly shifting rectangles around the screen.</p>
<p>The image that it manipulates will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</p> <h2>OPTIONS</h2>
<p><i>decayscreen</i> accepts the following options:</p>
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
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>Slow it down.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long to run before loading a new image. Default 120 seconds.</dd> 
<dt><b>--mode <i>mode</i></b></dt> 
<dd>The direction in which the image should tend to slide. Legal values are <i>random</i> (meaning pick one), <i>up</i>, <i>left</i>, <i>right</i>, <i>down</i>, <i>upleft</i>, <i>downleft</i>, <i>upright</i>, <i>downright</i>, <i>shuffle</i> (meaning prefer no particular direction), <i>in</i> (meaning move things toward the center), <i>out</i> (meaning move things away from the center), <i>melt</i> (meaning melt straight downward), <i>stretch</i> (meaning stretch the screen downward), and <i>fuzz</i> (meaning go blurry instead of melty).</dd> 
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
<p>Copyright 1992 by Vivek Khera. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Vivek Khera &lt;khera@cs.duke.edu&gt;, 05-Aug-93; based on code by David Wald, 1988. Modified by jwz, 28-Nov-1997. Modified by Rick Schultz &lt;rick@skapunx.net&gt; 05-Apr-1999. Modified by Vince Levey &lt;vincel@vincel.org&gt; 25-Oct-2001.</p>
