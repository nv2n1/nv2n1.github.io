---
title: "lament(6)"
name: "lament"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lament/"
description: "lament – animates the Lament Configuration"
---

<p>lament – animates the Lament Configuration</p> <h2>SYNOPSIS</h2>
<pre><code>lament [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay microseconds] [--fps] [--texture] [--no-texture] [--wireframe]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>lament</i> program draws an animation of a particular puzzle box repeatedly solving itself.</p> <h2>OPTIONS</h2>
<p><i>lament</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--texture</b></dt> 
<dd>Use texture maps. This is the default.</dd> 
<dt><b>--no-texture</b></dt> 
<dd>Do not use texture maps. This is boring and wrong.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Only draw outlines.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How long to pause between frames. Default is 20000, or 0.02 second.</dd> 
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
</dl> <h2>BUGS</h2>
<p>This hack is glacially slow on machines lacking hardware texture support.</p>
<p>Occasionally opens doors, admitting theologians of the Order of the Gash.</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 25-Jul-98.</p>
