---
title: "hydrostat(6)"
name: "hydrostat"
section: "6"
letter: "h"
url: "/docs/linux/man/6-hydrostat/"
description: "hydrostat – Wiggly squid or jellyfish with many tentacles."
---

<p>hydrostat – Wiggly squid or jellyfish with many tentacles.</p> <h2>SYNOPSIS</h2>
<pre><code>hydrostat [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed number] [--count number] [--head-radius number] [--tentacles number] [--thickness number] [--length number] [--gravity number] [--current number] [--friction number] [--no-pulse] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Wiggly squid or jellyfish with many tentacles. A muscular hydrostat is a biological structure used to move its host about, consisting of muscles with no skeletal support. It performs its hydraulic movement without fluid in a separate compartment, as in a hydrostatic skeleton.</p> <h2>OPTIONS</h2>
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
<dt><b>--speed <i>number</i></b></dt> 
<dd>Animation speed. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of squid. 1 - 100. Default: 10.</dd> 
<dt><b>--head-radius <i>number</i></b></dt> 
<dd>Head size. 10 - 100. Default: 60.</dd> 
<dt><b>--tentacles <i>number</i></b></dt> 
<dd>Number of tentacles. 3 - 100. Default: 40.</dd> 
<dt><b>--thickness <i>number</i></b></dt> 
<dd>Thickness of tentacles. 3 - 40. Default: 18.</dd> 
<dt><b>--length <i>number</i></b></dt> 
<dd>Length of tentacles. 10 - 150. Default: 70.</dd> 
<dt><b>--gravity <i>number</i></b></dt> 
<dd>Strength of gravity. 0 - 10.0. Default: 0.5.</dd> 
<dt><b>--current <i>number</i></b></dt> 
<dd>Strength of current. 0.0 - 10.0. Default: 0.25.</dd> 
<dt><b>--friction <i>number</i></b></dt> 
<dd>Coefficient of friction. 0.0 - 0.1. Default: 0.02.</dd> 
<dt><b>--pulse | --no-pulse</b></dt> 
<dd>Whether the squid should pulse. Default true.</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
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
<p>Copyright © 2016 by Justin Windle and Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Justin Windle and Jamie Zawinski.</p>
