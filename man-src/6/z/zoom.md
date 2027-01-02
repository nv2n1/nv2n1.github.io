---
title: "zoom(6)"
name: "zoom"
section: "6"
letter: "z"
url: "/docs/linux/man/6-zoom/"
description: "zoom – wander around magnified desktop"
---

<p>zoom – wander around magnified desktop</p> <h2>SYNOPSIS</h2>
<pre><code>zoom [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--delay usecs] [--duration secs] [--lenses] [--pixwidth pixels] [--pixheight pixels] [--pixspacex pixels] [--pixspacey pixels] [--lensoffsetx pixels] [--lensoffsety pixels] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zoom</i> program takes an image, magnifies it, and scrolls around it, fatbits-style.</p>
<p>The image that it manipulates will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</p> <h2>OPTIONS</h2>
<p><i>zoom</i> accepts the following options:</p>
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
<dt><b>--lenses</b></dt> 
<dd>Instead of doing magnification we just copy an offset region from the original image. If lensoffsetx &lt; pixwidth (and similarly for Y) then consecutive regions will overlap, giving the effect of looking through an array of lenses.</dd> 
<dt><b>--pixwidth <i>pixels</i></b></dt> 
<dd>Width of the magnified pixels.</dd> 
<dt><b>--pixheight <i>pixels</i></b></dt> 
<dd>Height of the magnified pixels.</dd> 
<dt><b>--pixspacex <i>pixels</i></b></dt> 
<dd>Amount of black space between magnified pixels (X direction).</dd> 
<dt><b>--pixspacey <i>pixels</i></b></dt> 
<dd>Amount of black space between magnified pixels (Y direction).</dd> 
<dt><b>--lensoffsetx <i>pixels</i></b></dt> 
<dd>Distance in X direction between consecutive copied regions (only effective when <i>-lenses</i> used).</dd> 
<dt><b>--lensoffsety <i>pixels</i></b></dt> 
<dd>Distance in Y direction between consecutive copied regions (only effective when <i>-lenses</i> used).</dd>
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
<p>Copyright © 2000 by James Macnicol. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>James Macnicol &lt;james.macnicol@mailexcite.com&gt;, 20-Nov-2000. Much code was shamelessly stolen from the <b>spotlight</b> hack and a few others.</p>
