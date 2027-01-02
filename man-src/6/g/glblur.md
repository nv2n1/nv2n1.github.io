---
title: "glblur(6)"
name: "glblur"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glblur/"
description: "glblur – 3D radial blur texture fields"
---

<p>glblur – 3D radial blur texture fields</p> <h2>SYNOPSIS</h2>
<pre><code>glblur [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--blursize number] [--no-wander] [--no-spin] [--spin [XYZ]] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This program draws a box and a few line segments, and generates a radial blur outward from it. This creates flowing field effects.</p>
<p>This is done by rendering the scene into a small texture, then repeatedly rendering increasingly-enlarged and increasingly-transparent versions of that texture onto the frame buffer. As such, it's quite graphics intensive: don't bother trying to run this if you don't have hardware-accelerated texture support. It will hurt your machine bad.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
<dt><b>--blursize <i>number</i></b></dt> 
<dd>How many copies of the scene should be laid down to make the vapor trail. Default: 15. Larger numbers create smoother fields, but are slower.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the object should wander around the screen.</dd> 
<dt><b>--spin [XYZ]</b></dt> 
<dd>Around which axes should the object spin?</dd> 
<dt><b>--no-spin</b></dt> 
<dd>None.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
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
<p>Copyright © 2002 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski, with inspiration from a tutorial by Dario Corno.</p>
