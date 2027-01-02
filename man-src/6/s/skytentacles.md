---
title: "skytentacles(6)"
name: "skytentacles"
section: "6"
letter: "s"
url: "/docs/linux/man/6-skytentacles/"
description: "skytentacles – 3D tentacles from the sky!"
---

<p>skytentacles – 3D tentacles from the sky!</p> <h2>SYNOPSIS</h2>
<pre><code>skytentacles [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay int] [--speed ratio] [--count int] [--slices int] [--length float] [--wiggliness ratio] [--flexibility ratio] [--color color] [--stripe-color color] [--sucker-color color] [--segments int] [--thickness ratio] [--no-smooth] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>There is a tentacled abomination in the sky. From above you it devours.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>int</i></b></dt> 
<dd>Delay between frames, in microseconds. Default 30000.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Less than 1 for slower, greater than 1 for faster. Default 1.</dd> 
<dt><b>--count <i>int</i></b></dt> 
<dd>How many tentacles. Default 8.</dd> 
<dt><b>--thickness <i>ratio</i></b></dt> 
<dd>Less than 1 for thinner tentacles, greater than 1 for thicker. Default 1.</dd> 
<dt><b>--length <i>ratio</i></b></dt> 
<dd>Length of the tentacles. Default 9.</dd> 
<dt><b>--wiggliness <i>ratio</i></b></dt> 
<dd>A measure of how bendy the tentacles are. Smaller numbers result in smoother flexing; larger numbers make it &quot;crinkly&quot;. Default 0.35.</dd> 
<dt><b>--flexibility <i>ratio</i></b></dt> 
<dd>Another measure of how bendy the tentacles are. Smaller numbers result in straighter tentacles; larger numbers result in more extreme curves. Default 0.35.</dd> 
<dt><b>--color <i>color</i></b></dt> 
 
<dt><b>--stripe-color <i>color</i></b></dt> 
 
<dt><b>--sucker-color <i>color</i></b></dt> 
<dd>The colors of the various parts of the tentacle. Default green with a redish stripe.</dd> 
<dt><b>--slices <i>int</i></b></dt> 
 
<dt><b>--segments <i>int</i></b></dt> 
<dd>Larger numbers increase number of polygons in the object mesh. Default 32.</dd> 
<dt><b>--no-smooth</b></dt> 
<dd>Make the tentacles appear faceted instead of smooth.</dd> 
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
<p>Copyright © 2008 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
