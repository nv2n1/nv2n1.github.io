---
title: "raverhoop(6)"
name: "raverhoop"
section: "6"
letter: "r"
url: "/docs/linux/man/6-raverhoop/"
description: "raverhoop – Simulates an LED hula hoop in a dark room."
---

<p>raverhoop – Simulates an LED hula hoop in a dark room.</p> <h2>SYNOPSIS</h2>
<pre><code>raverhoop [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--ncolors number] [--lights number] [--speed number] [--light-speed number] [--sustain number] [--no-wander] [--no-spin] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Simulates an LED hula hoop in a dark room. Oontz oontz oontz.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds).</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>The number of colors to use on the hoop. Default: 12.</dd> 
<dt><b>--lights <i>number</i></b></dt> 
<dd>The number of LEDs comprising the hoop. Default: 200.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed of the motion of the object. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--light-speed <i>number</i></b></dt> 
<dd>Speed at which the lights animate. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--sustain <i>number</i></b></dt> 
<dd>Speed at which the after-images / vapor trails fade away. 2.0 means they last twice as long, 0.5 means half as long.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the object should wander around the screen.</dd> 
<dt><b>--spin | --no-spin</b></dt> 
<dd>Whether the scene itself should spin.</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Whether to show a frames-per-second display at the bottom of the screen.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
