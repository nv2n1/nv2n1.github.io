---
title: "moebiusgears(6)"
name: "moebiusgears"
section: "6"
letter: "m"
url: "/docs/linux/man/6-moebiusgears/"
description: "moebiusgears – draw a moebius strip of interlocking gears."
---

<p>moebiusgears – draw a moebius strip of interlocking gears.</p> <h2>SYNOPSIS</h2>
<pre><code>moebiusgears [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay usecs] [--speed float] [--no-spin] [--no-wander] [--no-roll] [-count integer] [-teeth integer] [-wireframe] [-fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>moebiusgears</i> program draws a closed, interlinked chain of rotating gears. The layout of the gears follows the path of a moebius strip.</p> <h2>OPTIONS</h2>
<p><i>moebiusgears</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between frames of the animation, in microseconds. Default: 30000 (0.03 seconds.)</dd> 
<dt><b>--speed <i>float</i></b></dt> 
<dd>Larger numbers mean run faster. Default: 1.0.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Don't rotate the object.</dd> 
<dt><b>--no-wander</b></dt> 
<dd>Don't wander the object around the screen.</dd> 
<dt><b>--no-roll</b></dt> 
<dd>Don't slowly roll the moebius strip inside out.</dd> 
<dt><b>--count <i>integer</i></b></dt> 
<dd>How many gears to draw. Default: 17. Minimum 11, must be odd.</dd> 
<dt><b>--teeth <i>integer</i></b></dt> 
<dd>How many teeth to draw on each draw. Default: 15. Minimum 7, must be odd.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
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
<p>Copyright © 2007 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
