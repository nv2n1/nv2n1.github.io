---
title: "scooter(6)"
name: "scooter"
section: "6"
letter: "s"
url: "/docs/linux/man/6-scooter/"
description: "scooter – shows a journey through space tunnel and stars"
---

<p>scooter – shows a journey through space tunnel and stars</p> <h2>SYNOPSIS</h2>
<pre><code>scooter [--display host:display.screen] [--mono] [--delay millisecs] [--cycles cycles] [--count count] [--size size] [--ncolors colors] [--window] [--root] [--window-id number][--install | --noinstall] [--visual visual] [--fps | --no-fps] [--pair]</code></pre><h2>DESCRIPTION</h2>
<p><i>scooter</i> is a screensaver that shows endless journey through space tunnel and stars.</p> <h2>OPTIONS</h2>
<p><i>scooter</i> accepts the following options:</p>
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
<dt><b>--delay <i>milliseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 10, or about 1/100th second.</dd> 
<dt><b>--cycles <i>cycles</i></b></dt> 
<dd>How fast/slow the screensaver is. <i>cycles</i> takes number of cycles. The default is 5 cycles.</dd> 
<dt><b>--count <i>count</i></b></dt> 
<dd>Specifies how many doors in a tunnel can be rendered. Minimum is 4. Default is 24.</dd> 
<dt><b>--size <i>size</i></b></dt> 
<dd>Specifies how many stars outside the tunnel can be rendered. Default is 100.</dd> 
<dt><b>--ncolors <i>colors</i></b></dt> 
<dd>Specifies number of colors. A number that is less than or equals 2 means monochrome. --mono achieves the same thing.</dd> 
<dt><b>--pair</b></dt> 
<dd>Start screensaver in pairs (Not recommended)</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 by Sven Thoennissen. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Sven Thoennissen &lt;posse@gmx.net&gt;</p>
