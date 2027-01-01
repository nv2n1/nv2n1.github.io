---
title: "galaxy(6)"
name: "galaxy"
section: "6"
letter: "g"
url: "/docs/linux/man/6-galaxy/"
description: "galaxy – draws spinning galaxies"
---

<p>galaxy – draws spinning galaxies</p> <h2>SYNOPSIS</h2>
<p>galaxy [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--ncolors integer] [--delay microseconds] [--cycles integer] [--count integer] [--size integer] [--tracks] [--no-tracks] [--spin] [--no-spin]</p><p>[--fps]</p><h2>DESCRIPTION</h2>
<p>The <i>galaxy</i> program draws spinning galaxies.</p> <h2>OPTIONS</h2>
<p><i>galaxy</i> accepts the following options:</p>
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
<dd>How many colors should be used (if possible). Default 64. The colors used cycle through the hue, making N stops around the color wheel.</dd> 
<dt><b>--cycles <i>integer</i></b></dt> 
 
<dt><b>--count <i>integer</i></b></dt> 
 
<dt><b>--size <i>integer</i></b></dt> 
 
<dt><b>--tracks</b></dt> 
 
<dt><b>--no-tracks</b></dt> 
 
<dt><b>--spin</b></dt> 
 
<dt><b>--no-spin</b></dt> 
 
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
<p>Copyright © 1994 by Hubert Feyrer.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Original Amiga version by Uli Siegmund &lt;uli@wombat.okapi.sub.org&gt; <br/> for EGS in Cluster.</p>
<p>Ported from Cluster/EGS to C/Intuition by Harald Backert.</p>
<p>Ported to X11 and xlockmore by Hubert Feyrer &lt;hubert.feyrer@rz.uni-regensburg.de&gt;, 30-Sep-94.</p>
<p>Modified by David Bagley &lt;bagleyd@bigfoot.com&gt;, 23-Oct-94.</p>
<p>Modified by Dave Mitchell &lt;davem@magnet.com&gt;, 7-Apr-97.</p>
<p>Ability to run standalone or with <i>xscreensaver</i> added by Jamie Zawinski &lt;jwz@jwz.org&gt;, 10-May-97.</p>
