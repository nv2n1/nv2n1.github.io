---
title: "moire(6)"
name: "moire"
section: "6"
letter: "m"
url: "/docs/linux/man/6-moire/"
description: "moire – draw circular interference patterns"
---

<p>moire – draw circular interference patterns</p> <h2>SYNOPSIS</h2>
<pre><code>moire [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--delay seconds] [--random boolean] [--ncolors int] [--offset int] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>moire</i> program draws cool circular interference patterns.</p> <h2>OPTIONS</h2>
<p><i>moire</i> accepts the following options:</p>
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
<dt><b>--delay <i>seconds</i></b></dt> 
<dd>How long to wait before starting over. Default 5 seconds.</dd> 
<dt><b>--random <i>boolean</i></b></dt> 
<dd>Whether to ignore the foreground/background colors, and pick them randomly instead.</dd> 
<dt><b>--offset <i>integer</i></b></dt> 
<dd>The maximum random radius increment to use.</dd> 
<dt><b>--ncolors <i>integer</i></b></dt> 
<dd>How many colors should be allocated in the color ramp (note that this value interacts with <i>offset</i>.)</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 27-Apr-97, based on code by Michael D. Bayne &lt;mdb@go2net.com&gt;.</p>
