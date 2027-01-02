---
title: "rocks(6)"
name: "rocks"
section: "6"
letter: "r"
url: "/docs/linux/man/6-rocks/"
description: "rocks – animation of flying through an asteroid field"
---

<p>rocks – animation of flying through an asteroid field</p> <h2>SYNOPSIS</h2>
<pre><code>rocks [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--ncolors n] [--install] [--visual visual] [--count integer] [--delay usecs] [--speed integer] [--norotate] [--nomove] [-3d] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rocks</i> program draws an animation of an asteroid field moving past the observer (or vice versa). Sometimes the observer picks up spin on Z axis.</p> <h2>OPTIONS</h2>
<p><i>rocks</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>Make all the rocks the same color.</dd> 
<dt><b>--ncolors colors</b></dt> 
<dd>How many different colors to use. Default 5. Colors are chosen randomly.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--count <i>integer</i></b></dt> 
<dd>Maximum number of rocks to draw on the screen at once. Default 100.</dd> 
<dt><b>--speed <i>integer</i></b></dt> 
<dd>A measure of the speed with which the observer and the rocks pass each other, from 1 to 100. Default 100, meaning ``very fast.'' If you're on a slow display connection (the animation looks jerky) then try making this number smaller, and/or decreasing the number of rocks.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>Number of microseconds to delay between each frame. Default 50000, meaning about 1/20th second. Compare and contrast with <i>--speed</i>, above.</dd> 
<dt><b>--norotate</b></dt> 
<dd>Don't rotate the observer; just fly through the field on the level.</dd> 
<dt><b>--nomove</b></dt> 
<dd>Don't turn the observer; just fly straight ahead through the field.</dd> 
<dt><b>-3d</b></dt> 
<dd>Do red/blue 3d separations: if you look at the screen with 3d glasses, the rocks will be <i>jumping</i> right <i>out</i> at you. Oooooh, scaaary!</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>BUGS</h2>
<p>There should be an option to display doppler shift (a gravity rainbow.)</p>
<p>Speed of rotation should be settable.</p>
<p>Default speed of rotation should be relative to forward velocity.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Based on Lisp Machine code copyright 1988 John Nguyen &lt;johnn@hx.lcs.mit.edu&gt;.</p>
<p>Ported to C and X by Jamie Zawinski &lt;jwz@jwz.org&gt;, 13-aug-92.</p>
<p>Steering code by Jeremie Petit; 3D code by theiling@coli.uni-sb.de.</p>
