---
title: "rorschach(6)"
name: "rorschach"
section: "6"
letter: "r"
url: "/docs/linux/man/6-rorschach/"
description: "rorschach – simulate ink-blot patterns"
---

<p>rorschach – simulate ink-blot patterns</p> <h2>SYNOPSIS</h2>
<pre><code>rorschach [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--iterations integer] [--offset integer] [--xsymmetry] [--ysymmetry] [--erase-speed usecs] [--delay secs] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rorschach</i> program draws random patterns reminiscent of the psychological test of same name.</p> <h2>OPTIONS</h2>
<p><i>rorschach</i> accepts the following options:</p>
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
<dt><b>--iterations <i>integer</i></b></dt> 
<dd>How many dots should be drawn each time. Default 4000.</dd> 
<dt><b>--offset <i>integer</i></b></dt> 
<dd>How far apart the dots should be. Default 4 pixels.</dd> 
<dt><b>--xsymmetry</b></dt> 
<dd>Whether the images should be horizontally symmetrical. Default true.</dd> 
<dt><b>--ysymmetry</b></dt> 
<dd>Whether the images should be vertically symmetrical. Default false.</dd> 
<dt><b>--erase-speed <i>usecs</i></b></dt> 
<dd>This controls the speed at which the screen will be erased. (Delay between erasing of individual lines.)</dd> 
<dt><b>--delay <i>seconds</i></b></dt> 
<dd>This sets the number of seconds that the figure will be on the screen.</dd> 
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
</dl> <h2>BUGS</h2>
<p>May call your sanity into question.</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 13-aug-92.</p>
