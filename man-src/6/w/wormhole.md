---
title: "wormhole(6)"
name: "wormhole"
section: "6"
letter: "w"
url: "/docs/linux/man/6-wormhole/"
description: "wormhole – animation of flying through a wormhole"
---

<p>wormhole – animation of flying through a wormhole</p> <h2>SYNOPSIS</h2>
<pre><code>wormhole [--display host:display.screen] [--window] [--visual visual] [--root] [--window-id number] [--stars n] [--delay usecs] [--zspeed n] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>wormhole</i> program shows an animation of flying through a tunnel surrounded by streaks of light.</p> <h2>OPTIONS</h2>
<p><i>wormhole</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>Make all the rocks the same color.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--stars <i>integer</i></b></dt> 
<dd>Number of stars to create every animation loop.</dd> 
<dt><b>--zspeed <i>integer</i></b></dt> 
<dd>Speed light streaks fly by.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>Number of microseconds to delay between each frame. Default 10000, meaning about 1/100th second. Compare and contrast with <i>--zspeed</i>, above.</dd> 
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
<p>Copyright © 2004 by Jon Rafkind. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jon Rafkind &lt;jon@rafkind.com&gt;</p>
