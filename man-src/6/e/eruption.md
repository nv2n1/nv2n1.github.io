---
title: "eruption(6)"
name: "eruption"
section: "6"
letter: "e"
url: "/docs/linux/man/6-eruption/"
description: "Eruption – eruption of pieces of hot volcanic rock"
---

<p>Eruption – eruption of pieces of hot volcanic rock</p> <h2>SYNOPSIS</h2>
<pre><code>Eruption [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--ncolors number] [--nParticles number] [-Heat number] [-Cooling number] [-Gravity number] [--delay number] [--cycles number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This hack creates an eruption of pieces of hot volcanic rock.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>Number of Colors. Default: 256.</dd> 
<dt><b>--particles <i>number</i></b></dt> 
<dd>Number of Particles. Default: 300.</dd> 
<dt><b>--cooloff <i>number</i></b></dt> 
<dd>Eruption Cooloff. Default: 2.</dd> 
<dt><b>--heat <i>number</i></b></dt> 
<dd>Heat of Eruption. Default: 256.</dd> 
<dt><b>--gravity <i>number</i></b></dt> 
<dd>Gravity. Default: 1.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 5000 (0.01 seconds.).</dd> 
<dt><b>--cycles <i>number</i></b></dt> 
<dd>Duration. 10 - 3000. Default: 80.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://demo-effects.sourceforge.net/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2003 by W.P. van Paassen. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>W.P. van Paassen</p>
