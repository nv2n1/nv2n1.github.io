---
title: "photopile(6)"
name: "photopile"
section: "6"
letter: "p"
url: "/docs/linux/man/6-photopile/"
description: "photopile – displays multiple images in a periodically shuffled pile"
---

<p>photopile – displays multiple images in a periodically shuffled pile</p> <h2>SYNOPSIS</h2>
<pre><code>photopile [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--count int] [--scale factor] [--maxTilt degrees] [--titles | --no-titles] [--polaroid | --no-polaroid] [--shadows | --no-shadows] [--font font] [--speed ratio] [--duration seconds] [--fps] [--debug] [--wireframe]</code></pre><h2>DESCRIPTION</h2>
<p>Loads several random images, and displays them as if lying in a random pile. The pile is periodically reshuffled, with new images coming in and old ones being thrown out.</p>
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
<dt><b>--count <i>int</i></b></dt> 
<dd>How many images to display. Default 7.</dd> 
<dt><b>--scale <i>factor</i></b></dt> 
<dd>Size of images in relation to the size of the window. Default 0.4.</dd> 
<dt><b>--maxTilt <i>degrees</i></b></dt> 
<dd>Maximum deviation from vertical. Default 50 degrees.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>Every <i>duration</i> seconds, one of the images will be replaced with a new one. Default 5 seconds.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Speed up or slow down the animation. 0.5 means half as fast as the default; 2.0 means twice as fast.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
<dt><b>--titles <b>| --no-titles</b></b></dt> 
<dd>Whether to display the file names of the images beneath them. Default: yes.</dd> 
<dt><b>--polaroid <b>| --no-polaroid</b></b></dt> 
<dd>Whether to simulate images taken by an instant camera. Default: yes.</dd> 
<dt><b>--shadows <b>| --no-shadows</b></b></dt> 
<dd>Whether to draw images with drop shadows. Default: no.</dd> 
<dt><b>--font <i>font-name</i></b></dt> 
<dd>The font to use for the initial loading screen and for image titles.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) <b>xscreensaver-getimage</b>(6x) <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b>carousel</b>(6x) <b>glslideshow</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 by Jamie Zawinski. Copyright © 2008 by Jens Kilian.</p>
<p>Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jens Kilian.</p>
