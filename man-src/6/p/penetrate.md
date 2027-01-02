---
title: "penetrate(6)"
name: "penetrate"
section: "6"
letter: "p"
url: "/docs/linux/man/6-penetrate/"
description: "penetrate – simulates a classic arcade shooting game"
---

<p>penetrate – simulates a classic arcade shooting game</p> <h2>SYNOPSIS</h2>
<pre><code>penetrate [--display host:display.screen] [--root] [--window] [--window-id number] [--install] [--noinstall] [--visual visual] [--bgrowth microseconds] [--lrate number] [--smart number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p><i>Penetrate</i> simulates the arcade classic with the cities and the stuff shooting down from the sky and stuff. The computer plays against itself, desperately defending the forces of good against those thingies raining down. Bonus cities are awarded at ever-increasing intervals. Every five levels appears a bonus round. The computer player gets progressively more intelligent as the game progresses. Better aim, more economical with ammo, and better target selection. Points are in the bottom right, and high score is in the bottom left. Start with -smart to have the computer player skip the learning process.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--display <i>host:display.screen</i></b></dt> 
<dd>Specifies which X display we should use.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--noinstall</b></dt> 
<dd>Don't install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual. Possible choices include  </dd>
</dl>
<p>default, best, mono, monochrome, gray, grey, color, staticgray, staticcolor, truecolor, grayscale, greyscale, pseudocolor, directcolor, <i>number</i></p><p>If a decimal or hexadecimal number is used, <b>XGetVisualInfo</b>(3X) is consulted to obtain the required visual.</p> <dl> 
<dt><b>--foreground <i>color</i></b></dt> 
<dd>Specifies the default foreground color.</dd> 
<dt><b>--background <i>color</i></b></dt> 
<dd>Specifies the default background color.</dd> 
<dt><b>--bgrowth <i>integer</i></b></dt> 
<dd>Specifies the growth rate of the bomb explosions.</dd> 
<dt><b>--lrate <i>integer</i></b></dt> 
<dd>Set the initial rate of laser fire.</dd> 
<dt><b>-smart</b></dt> 
<dd>Have the computer player skip the learning process.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>BUGS</h2>
<p>The layout of the screen isn't quite the same as the game this program tries to emulate. In this this program, the missiles come out of the cities; when really, there are supposed to be three missile bases on hills, with the cities in the valleys between them.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999 Adam Miller. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Adam Miller &lt;adum@aya.yale.edu&gt;, 1999.</p>
