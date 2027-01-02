---
title: "timetunnel(6)"
name: "timetunnel"
section: "6"
letter: "t"
url: "/docs/linux/man/6-timetunnel/"
description: "timetunnel – Plasma tunnels fade in and out"
---

<p>timetunnel – Plasma tunnels fade in and out</p> <h2>SYNOPSIS</h2>
<pre><code>timetunnel [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--start number] [--end number] [--dilate number] [--no-logo] [--reverse] [--no-fog] [--no-texture] [--wireframe] [--fps] [--tardis texture] [--head texture] [--marquee texture] [--tun1 texture] [--tun2 texture] [--tun3 texture]</code></pre><h2>DESCRIPTION</h2>
<p>Draws an animation similar to the opening and closing effects on the Dr. Who television show.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--start <i>number</i></b></dt> 
<dd>Start time of loop, 0.0 - 30.00. Default 0.0. May be identical to end time.</dd> 
<dt><b>--end <i>number</i></b></dt> 
<dd>End time of loop, 0.0 - 30.00. Default 27.79. May be identical to start time.</dd> 
<dt><b>--dilate <i>number</i></b></dt> 
<dd>Scale time to speed or slow simulation. Numbers less than one slow it down.</dd> 
<dt><b>--no-logo</b></dt> 
<dd>Show only tunnels, no logos, etc.</dd> 
<dt><b>--reverse</b></dt> 
<dd>Play in reverse, including tunnels.</dd> 
<dt><b>--no-fog</b></dt> 
<dd>Turn off fog.</dd> 
<dt><b>--no-texture</b></dt> 
<dd>Turn off textures.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Show as wire frame.</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Whether to show a frames-per-second display at the bottom of the screen.</dd> 
<dt><b>--tardis <i>texture</i></b></dt> 
<dd>Specify an xpm file to override default tardis texture.</dd> 
<dt><b>--head <i>texture</i></b></dt> 
<dd>Specify an xpm file to override default Dr. Who head texture.</dd> 
<dt><b>--marquee <i>texture</i></b></dt> 
<dd>Specify an xpm file to override default show marquee texture.</dd> 
<dt><b>--tun1 <i>texture</i></b></dt> 
<dd>Specify an xpm file to override default tardis tunnel texture.</dd> 
<dt><b>--tun2 <i>texture</i></b></dt> 
<dd>Specify an xpm file to override default middle tunnel texture.</dd> 
<dt><b>--tun3 <i>texture</i></b></dt> 
<dd>Specify an xpm file to override default final tunnel texture.</dd>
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
<p>Copyright © 2005 by Sean Brennan. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Sean Brennan &lt;zettix@yahoo.com&gt;</p>
