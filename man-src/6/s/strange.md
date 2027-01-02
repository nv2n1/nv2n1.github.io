---
title: "strange(6)"
name: "strange"
section: "6"
letter: "s"
url: "/docs/linux/man/6-strange/"
description: "strange – draws strange attractors"
---

<p>strange – draws strange attractors</p> <h2>SYNOPSIS</h2>
<p>strange [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--ncolors integer] [--delay microseconds]</p><p>[--fps]</p><h2>DESCRIPTION</h2>
<p>The <i>strange</i> program draws strange attractors</p> <h2>OPTIONS</h2>
<p><i>strange</i> accepts the following options:</p>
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
<dt><b>--ncolors <i>integer</i></b></dt> 
<dd>How many colors should be used (if possible). Default 100. The colors are chosen randomly.</dd> 
<dt><b>--points <i>integer</i></b></dt> 
<dd>Change the number of points/iterations each frame. Default 5500. More than 6000 activates the accumulator, which makes parts of the image brighter or darker depending on how often the attractor hits each pixel.</dd> 
<dt><b>--point-size <i>integer</i></b></dt> 
<dd>Changes the size of individual points. Default 1.</dd> 
<dt><b>--zoom <i>float</i></b></dt> 
<dd>Zooms in or out. Default 0.9.</dd> 
<dt><b>--brightness <i>float</i></b></dt> 
<dd>Adjusts the brightness for accumulator mode. Default 1.0.</dd> 
<dt><b>--motion-blur <i>float</i></b></dt> 
<dd>Adds motion blur. Default 3.0, no motion blur is 1.0.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xlock/">xlock</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997 by Massimino Pascal.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Massimino Pascal &lt;Pascal.Massimon@ens.fr&gt;, 1997.</p>
<p>Ability to run standalone or with <i>xscreensaver</i> added by Jamie Zawinski &lt;jwz@jwz.org&gt;, 10-May-97.</p>
