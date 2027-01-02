---
title: "vfeedback(6)"
name: "vfeedback"
section: "6"
letter: "v"
url: "/docs/linux/man/6-vfeedback/"
description: "vfeedback – Simulates video feedback."
---

<p>vfeedback – Simulates video feedback.</p> <h2>SYNOPSIS</h2>
<pre><code>vfeedback [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--tv-color number] [--tv-tint number] [--noise number] [--tv-brightness number] [--tv-contrast number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Simulates video feedback: pointing a video camera at an NTSC television.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--tv-color <i>number</i></b></dt> 
<dd>Color Knob. 0 - 1000.	Default: 70.</dd> 
<dt><b>--tv-tint <i>number</i></b></dt> 
<dd>Tint Knob. 0 - 100. Default: 5.</dd> 
<dt><b>--noise <i>number</i></b></dt> 
<dd>Analog noise.	0.0 - 0.2. Default: 0.02.</dd> 
<dt><b>--darken <i>number</i></b></dt> 
<dd>Darken the looped image.	0.0 - 1.0. Default: 0.7.</dd> 
<dt><b>--tv-brightness <i>number</i></b></dt> 
<dd>Brightness Knob. 0.0 - 100.0.	Default: 3.0.</dd> 
<dt><b>--tv-contrast <i>number</i></b></dt> 
<dd>Contrast Knob.	0 - 1500. Default: 1000.</dd> 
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
<p>Copyright © 2018 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
