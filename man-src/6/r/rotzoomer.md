---
title: "rotzoomer(6)"
name: "rotzoomer"
section: "6"
letter: "r"
url: "/docs/linux/man/6-rotzoomer/"
description: "rotzoomer – animated rotations and scalings of portions of the screen"
---

<p>rotzoomer – animated rotations and scalings of portions of the screen</p> <h2>SYNOPSIS</h2>
<pre><code>rotzoomer [--display host:display.screen] [--move | --no-move] [--delay millisecs] [--duration secs] [--n count] [--shm | --no-shm] [--window] [--root] [--window-id number][--install] [--visual visual] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rotzoomer</i> program grabs an image, then picks rectangles and draws scaled and rotated animations of that section.</p>
<p>The image that it manipulates will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</p> <h2>OPTIONS</h2>
<p><i>rotzoomer</i> accepts the following options:</p>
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
<dt><b>--delay <i>milliseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 10, or about 1/100th second.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long to run before loading a new image. Default 120 seconds.</dd> 
<dt><b>--move</b></dt> 
<dd>Make the rectangles should wander around the screen.</dd> 
<dt><b>--no-move</b></dt> 
<dd>Make the rectangles be stationary. This is the default.</dd> 
<dt><b>--n <i>count</i></b></dt> 
<dd>How many rectangles to animate simultaneously. Default 2.</dd> 
<dt><b>--no-shm</b></dt> 
<dd>Disable use of the SHM extension, even if it appears to be available.</dd> 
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
<p>Copyright © 2001 by Claudio Matsuoka. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Claudio Matsuoka &lt;claudio@helllabs.org&gt;</p>
