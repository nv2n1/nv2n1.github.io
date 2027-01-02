---
title: "flame(6)"
name: "flame"
section: "6"
letter: "f"
url: "/docs/linux/man/6-flame/"
description: "flame – draw weird cosmic fractals"
---

<p>flame – draw weird cosmic fractals</p> <h2>SYNOPSIS</h2>
<pre><code>flame [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--colors integer] [--iterations integer] [--points integer] [--delay microseconds] [--delay2 microseconds] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>flame</i> program generates colorful fractal displays.</p> <h2>OPTIONS</h2>
<p><i>flame</i> accepts the following options:</p>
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
<dt><b>--colors <i>integer</i></b></dt> 
<dd>How many colors should be used (if possible). Default 64.</dd> 
<dt><b>--iterations <i>integer</i></b></dt> 
<dd>How many fractals to generate. Default 25.</dd> 
<dt><b>--points <i>integer</i></b></dt> 
<dd>How many pixels to draw for each fractal. Default 10000.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How long we should wait between drawing each fractal. Default 50000, or about 1/20th second.</dd> 
<dt><b>--delay2 <i>microseconds</i></b></dt> 
<dd>How long we should wait before clearing the screen when each run ends. Default 2000000, or two seconds.</dd> 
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
<p>Copyright © 1991 by Patrick J. Naughton</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Scott Graves &lt;spot@cs.cmu.edu&gt;, 06-Jun-91.n</p>
<p>Ability to run standalone or with <i>xscreensaver</i> added by Jamie Zawinski &lt;jwz@jwz.org&gt;, 18-Oct-93.</p>
