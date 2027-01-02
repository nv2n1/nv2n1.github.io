---
title: "energystream(6)"
name: "energystream"
section: "6"
letter: "e"
url: "/docs/linux/man/6-energystream/"
description: "energystream – a flow of particles which form an energy stream"
---

<p>energystream – a flow of particles which form an energy stream</p> <h2>SYNOPSIS</h2>
<pre><code>energystream [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--no-wander] [--no-spin] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a set of flowing particles with camera flying around and through it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the camera should wander around the screen.</dd> 
<dt><b>--spin | --no-spin</b></dt> 
<dd>Whether the camera should spin.</dd> 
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
<p>Copyright © 2016 by Eugene Sandulenko. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Eugene Sandulenko.</p>
