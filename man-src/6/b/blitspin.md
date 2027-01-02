---
title: "blitspin(6)"
name: "blitspin"
section: "6"
letter: "b"
url: "/docs/linux/man/6-blitspin/"
description: "blitspin – rotate a bitmap in an interesting way"
---

<p>blitspin – rotate a bitmap in an interesting way</p> <h2>SYNOPSIS</h2>
<pre><code>blitspin [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number] [--mono] [--install] [--visual visual] [--bitmap filename] [--delay usecs] [--delay2 usecs] [--duration secs]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>blitspin</i> program repeatedly rotates a bitmap by 90 degrees by using logical operations: the bitmap is divided into quadrants, and the quadrants are shifted clockwise. Then the same thing is done again with progressively smaller quadrants, except that all sub-quadrants of a given size are rotated in parallel. So this takes <b>O(16*log2(N))</b> blits of size NxN, with the limitation that the image must be square, and the size must be a power of 2.</p> <h2>OPTIONS</h2>
<p><i>blitspin</i> accepts the following options:</p>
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
<dt><b>--bitmap <i>filename</i></b></dt> 
<dd>The file name of a bitmap to rotate. It need not be square: it will be padded with the background color. If unspecified or the string <i>(default)</i>, a builtin bitmap is used. <p>If support for the <i>XPM</i> library was enabled at compile-time, the specified file may be in <i>XPM</i> format as well as <i>XBM</i>, and thus may be a color image.</p> <p>The <b>*bitmapFilePath</b> resource will be searched if the bitmap name is not a fully-qualified pathname.</p> </dd> 
<dt><b>--grab-screen</b></dt> 
<dd>If this option is specified, then the image which is spun will be grabbed from the portion of the screen underlying the blitspin window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How long to delay between steps of the rotation process, in microseconds. Default is 500000, one-half second.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long to run before loading a new image. Default 120 seconds.</dd> 
<dt><b>--delay2 <i>microseconds</i></b></dt> 
<dd>How long to delay between each 90-degree rotation, in microseconds. Default is 500000, one-half second. <b>DISPLAY</b> to get the default host and display number.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>XENVIRONMENT</b> to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</p>
<dl> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992, 1993, 1997, 2001 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 17-aug-92.</p>
<p>Based on SmallTalk code which appeared in the August 1981 issue of Byte magazine.</p>
