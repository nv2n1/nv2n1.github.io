---
title: "deco(6)"
name: "deco"
section: "6"
letter: "d"
url: "/docs/linux/man/6-deco/"
description: "deco – draw tacky 70s basement wall panelling"
---

<p>deco – draw tacky 70s basement wall panelling</p> <h2>SYNOPSIS</h2>
<pre><code>deco [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number] [--mono] [--install] [--visual visual] [--delay seconds] [--max-depth int] [--min-width int] [--min-height int] [--line-width yIint] [--smooth-colors] [--golden-ratio] [--mondrian] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>deco</i> program subdivides and colors rectangles randomly. It looks kind of like Brady-Bunch-era rec-room wall paneling. (Raven says: &quot;This screensaver is ugly enough to peel paint.&quot;) Can also produce more aesthetically pleasing displays via options.</p> <h2>OPTIONS</h2>
<p><i>deco</i> accepts the following options:</p>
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
<dt><b>--max-depth <i>integer</i></b></dt> 
<dd>How deep to subdivide. Default 12.</dd> 
<dt><b>--min-width <i>integer</i></b></dt> 
 
<dt><b>--min-height <i>integer</i></b></dt> 
<dd>The size of the smallest rectangle to draw. Default 20x20.</dd> 
<dt><b>--line-width <i>integer</i></b></dt> 
<dd>Width of lines drawn between rectangles. Default zero (minimal width).</dd> 
<dt><b>--smooth-colors</b></dt> 
 
<dt><b>--no-smooth-colors</b></dt> 
<dd>Whether to use a smooth color palette instead of a random one. Less jarring. Default False.</dd> 
<dt><b>--golden-ratio</b></dt> 
 
<dt><b>--no-golden-ratio</b></dt> 
<dd>Whether to subdivide rectangles using the golden ratio instead of 1/2. This ratio is supposed to be more aesthetically pleasing. Default false.</dd> 
<dt><b>--mondrian</b></dt> 
 
<dt><b>--no-mondrian</b></dt> 
<dd>Whether to imitiate style of some famous paintings by Piet Mondrian. Overrides line-width and colormap options. Default false.</dd> 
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
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 26-Apr-97, based on code by Michael D. Bayne &lt;mdb@go2net.com&gt;. Golden ratio and Mondrian settings by Lars Huttar.</p>
