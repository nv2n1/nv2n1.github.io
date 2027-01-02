---
title: "blocktube(6)"
name: "blocktube"
section: "6"
letter: "b"
url: "/docs/linux/man/6-blocktube/"
description: "blocktube – draws a swirling, falling tunnel of reflective slabs"
---

<p>blocktube – draws a swirling, falling tunnel of reflective slabs</p> <h2>SYNOPSIS</h2>
<pre><code>blocktube [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--holdtime number] [--changetime number] [--no-texture] [--no-fog] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Blocktube draws a swirling, falling tunnel of reflective slabs. They fade from hue to hue.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 40000 (0.04 seconds.).</dd> 
<dt><b>--holdtime <i>number</i></b></dt> 
<dd>How long to stay on the same color. Default: 1000 frames.</dd> 
<dt><b>--changetime <i>number</i></b></dt> 
<dd>How long it takes to fade to a new color. Default: 200 frames.</dd> 
<dt><b>--no-texture</b></dt> 
<dd>Draw solid blocks intstead of reflective blocks.</dd> 
<dt><b>--no-fog</b></dt> 
<dd>Do not make blocks in the distance be darker.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Only draw outlines.</dd> 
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
<p>Copyright © 2003 by Lars Damerow. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Lars Damerow &lt;lars@oddment.org&gt;</p>
