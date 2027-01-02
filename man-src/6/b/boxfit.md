---
title: "boxfit(6)"
name: "boxfit"
section: "6"
letter: "b"
url: "/docs/linux/man/6-boxfit/"
description: "boxfit – fills space with a gradient of growing boxes or circles."
---

<p>boxfit – fills space with a gradient of growing boxes or circles.</p> <h2>SYNOPSIS</h2>
<pre><code>boxfit [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay usecs] [--count int] [--growby int] [--spacing int] [--border int] [--circles | --squares | --random] [--grab] [--peek] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Packs the screen with growing boxes or circles, colored according to a horizontal or vertical gradient. The objects grow until they touch, then stop. When the screen is full, they shrink away and the process restarts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 20000, or about 0.02 seconds.</dd> 
<dt><b>--count <i>int</i></b></dt> 
<dd>How many boxes or circles to animate simultaneously; default 50. Smaller numbers yield larger boxes/circles.</dd> 
<dt><b>--growby <i>int</i></b></dt> 
<dd>How many pixels the objects should grow by, each frame. Default 1.</dd> 
<dt><b>--spacing <i>int</i></b></dt> 
<dd>How many pixels of space should be left between the objects. Default 1.</dd> 
<dt><b>--border <i>int</i></b></dt> 
<dd>Thickness of the colored border around each object. Default 1.</dd> 
<dt><b>--circles<b> | --squares</b> | --random<b></b></b></dt> 
<dd>Draw circles, squares, or choose randomly (the default).</dd> 
<dt><b>--grab</b></dt> 
<dd>Normally it colors the boxes with a horizontal or vertical gradient. If <i>--grab</i> is specified, it will instead load a random image, and color the boxes according to the colors in that image. As the picture fills in, some features of the underlying image may become recognisable. <p>When grabbing images, the image will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</p> </dd> 
<dt><b>--peek</b></dt> 
<dd>This option says to briefly show you the underlying image before beginning. The default is not to show the unadulterated image at all. (This only has an effect when <i>--grab</i> is used.)</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
