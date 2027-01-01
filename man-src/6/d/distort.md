---
title: "distort(6)"
name: "distort"
section: "6"
letter: "d"
url: "/docs/linux/man/6-distort/"
description: "distort – distort the content of the screen in interesting ways"
---

<p>distort – distort the content of the screen in interesting ways</p> <h2>SYNOPSIS</h2>
<pre><code>distort [--root] [--window-id number][--window] [--mono] [--install] [--noinstall] [--visual visual] [--window-id window-id] [--delay usecs] [--duration secs] [--radius pixels] [--speed int] [--number int] [--swamp] [--bounce] [--reflect] [--vortex] [--magnify] [--blackhole] [--slow] [--shm] [--no-shm] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>distort</i> program takes an image and lets circular zones of distortion wander randomly around it, distorting what is under them. The mode of distortion and the overall behaviour of the zones can be influenced in various ways.</p>
<p>The image that it manipulates will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</p> <h2>OPTIONS</h2>
<p><i>distort</i> accepts the following options:</p>
<dl> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--noinstall</b></dt> 
<dd>Don't install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window-id <i>window-id</i></b></dt> 
<dd>Specify which window id to use.</dd> 
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>Specify the delay between subsequent animation frames in microseconds.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long to run before loading a new image. Default 120 seconds.</dd> 
<dt><b>--radius <i>pixels</i></b></dt> 
<dd>Specify the radius of the distortion zone in pixels.</dd> 
<dt><b>--speed <i>int</i></b></dt> 
<dd>Specify the speed at which the distortion zone moves, where 0 is slow, higher numbers are faster (10 is pretty fast.)</dd> 
<dt><b>--number <i>int</i></b></dt> 
<dd>Specify the number of distortion zones.</dd> 
<dt><b>--swamp</b></dt> 
<dd>Instead of letting zones wander around, let small zones pop up like bubbles in a swamp and leave permanent distortion. <b>WARNING:</b> this option uses a <i>colossal</i> amount of memory: keep the <i>--radius</i> small when using <i>--swamp</i>.</dd> 
<dt><b>--bounce</b></dt> 
<dd>Let zones wander around and bounce off the window border. This is the default.</dd> 
<dt><b>--reflect</b></dt> 
<dd>Mode of distortion that resembles reflection by a cylindrical mirror.</dd> 
<dt><b>--vortex</b></dt> 
<dd>Whirlpool-shaped distortion. Way cool.</dd> 
<dt><b>--magnify</b></dt> 
<dd>This mode of distortion looks like a magnifying glass.</dd> 
<dt><b>--blackhole</b></dt> 
<dd>Suck your pixels beyond the event horizon. Favourite mode of Dr Stephen Hawking.</dd> 
<dt><b>--slow</b></dt> 
<dd>Make the zone wander slower.</dd> 
<dt><b>--shm</b></dt> 
<dd>Use shared memory extension.</dd> 
<dt><b>--no-shm</b></dt> 
<dd>Don't use shared memory extension.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998 by Jonas Munsin and Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHORS</h2>
<p>Jonas Munsin &lt;jmunsin@iki.fi&gt; and Jamie Zawinski &lt;jwz@jwz.org&gt;. This manual page by Matthias Warkus &lt;mawa@iname.com&gt;, 17-Oct-1999.</p>
