---
title: "halo(6)"
name: "halo"
section: "6"
letter: "h"
url: "/docs/linux/man/6-halo/"
description: "halo – draw circular patterns"
---

<p>halo – draw circular patterns</p> <h2>SYNOPSIS</h2>
<pre><code>halo [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--count int] [--delay usecs] [--mode seuss | ramp | random ] [--animate] [--colors integer] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>halo</i> program draws cool patterns based on circles.</p> <h2>OPTIONS</h2>
<p><i>halo</i> accepts the following options:</p>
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
<dt><b>--count <i>integer</i></b></dt> 
<dd>How many circles to draw. Default 0, meaning random.</dd> 
<dt><b>--mode seuss | ramp | random</b></dt> 
<dd>In <i>seuss</i> mode, alternating striped curves will be drawn. <p>In <i>ramp</i> mode, a color ramp will be drawn.</p> <p><i>random</i> means pick the mode randomly.</p> </dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 100000, or about 0.1 second.</dd> 
<dt><b>--colors <i>integer</i></b></dt> 
<dd>How many colors to use. Default 100.</dd> 
<dt><b>--animate</b></dt> 
<dd>If specified, then the centerpoints of the circles will bounce around. Otherwise, the circles will be drawn once, erased, and a new set of circles will be drawn.</dd> 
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
<p>Copyright © 1993 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 6-jul-93.</p>
