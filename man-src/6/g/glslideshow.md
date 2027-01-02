---
title: "glslideshow(6)"
name: "glslideshow"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glslideshow/"
description: "glslideshow – slideshow of images using smooth zooming and fades"
---

<p>glslideshow – slideshow of images using smooth zooming and fades</p> <h2>SYNOPSIS</h2>
<pre><code>glslideshow [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--duration seconds] [--zoom percent] [--pan seconds] [--fade seconds] [--titles] [--letterbox | --clip] [--delay usecs] [--fps] [--debug] [--wireframe] [--cutoff int]</code></pre><h2>DESCRIPTION</h2>
<p>Loads a random sequence of images and smoothly scans and zooms around in each, fading from pan to pan.</p>
<p>This program requires a good video card capable of supporting large textures.</p>
<p>To specify the directory that images are loaded from, run <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) and click on the &quot;Advanced&quot; tab.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long each image will be displayed before loading a new one. Default 30 seconds.</dd> 
<dt><b>--pan <i>seconds</i></b></dt> 
<dd>How long each pan-and-zoom should last. Default 6 seconds. <p>With the default settings of <i>--pan 6 --duration 30</i>, each image will be displayed five times (30/6), and then a new image will be loaded. If you want a new image to be loaded at each fade, then set <i>--pan</i> and <i>--duration</i> to the same value.</p> </dd> 
<dt><b>--fade <i>seconds</i></b></dt> 
<dd>How long each cross-fade between images should last. Default 2 seconds. If set to 0, then no cross-fading will be done (all transitions will be jump-cuts.) <p>Note that fades are included in the pan time, so <i>--fade</i> cannot be larger than <i>--pan</i>.</p> </dd> 
<dt><b>--zoom <i>number</i></b></dt> 
<dd>Amount to zoom and pan as a percentage. Default: 75, meaning that 75% or more of each image will always be visible. If set to 100%, then the images will always fill the screen, and no panning or zooming will occur. (Images will still smoothly fade from one to another if <i>--fade</i> is non-zero.)</dd> 
<dt><b>--titles</b></dt> 
<dd>Whether to print the file name of the current image in the upper left corner.</dd> 
<dt><b>--letterbox</b></dt> 
<dd>In &quot;letterbox&quot; mode, when an image is not the same aspect ratio as the screen, black bars will appear at the top/bottom or left/right so that the whole image can be displayed. This is the default.</dd> 
<dt><b>--clip</b></dt> 
<dd>In &quot;clip&quot; mode, when an image is not the same aspect ratio as the screen, we will zoom in further until the image takes up the whole screen. This is the opposite of <i>--letterbox</i>.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--cutoff <i>number</i></b></dt> 
<dd>If the frame rate we are achieving is lower than this, then panning, fading, and zooming will be disabled. Default 5 FPS. <p>The idea here is that if your machine can't maintain a decent frame rate, then it must not have fast 3D hardware, so we might as well behave in a simpler manner. Set this to 0 to disable this check.</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>Prints debugging info to stderr.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Another debug mode.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>carousel</b>(6x) <b>photopile</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2005 by Jamie Zawinski, based on an earlier version that was Copyright © 2002 by Mike Oliphant.</p>
<p>Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski and Mike Oliphant.</p>
