---
title: "glmatrix(6)"
name: "glmatrix"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glmatrix/"
description: "glmatrix – simulates the title sequence effect of the movie"
---

<p>glmatrix – simulates the title sequence effect of the movie</p> <h2>SYNOPSIS</h2>
<pre><code>glmatrix [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay usecs] [--speed ratio] [--density pct] [--no-fog] [--no-waves] [--no-rotate] [--binary] [--hexadecimal] [--dna] [--clock] [--timefmt fmt] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>glmatrix</i> program draws the 3D &quot;digital rain&quot; effect, as seen in the title sequence of the Wachowski brothers' film, &quot;The Matrix&quot;.</p>
<p>Also see <b>xmatrix</b>(6x) for a 2D rendering of the similar effect that appeared on the computer monitors actually <i>in</i> the movie.</p> <h2>OPTIONS</h2>
<p><i>glmatrix</i> accepts the following options:</p>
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
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between frames of the animation, in microseconds: default 30000.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>How fast the glyphs should move; default 1.0. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--density <i>percentage</i></b></dt> 
<dd>The approximate percentage of the screen that should be filled with characters at any given time. Default 20%.</dd> 
<dt><b>--no-fog</b></dt> 
<dd>By default, glyphs are dimmer the farther away they are. This argument disables that.</dd> 
<dt><b>--no-waves</b></dt> 
<dd>By default, waves of color roll down the columns of glyphs. This argument disables that.</dd> 
<dt><b>--no-rotate<i></i></b></dt> 
<dd>By default, the scene slowly tilts and rotates. This argument disables that.</dd> 
<dt><b>--binary<i></i></b></dt> 
<dd>Instead of displaying Matrix glyphs, only display ones and zeros.</dd> 
<dt><b>--hexadecimal<i></i></b></dt> 
<dd>Instead of displaying Matrix glyphs, display hexadecimal digits.</dd> 
<dt><b>--dna<i></i></b></dt> 
<dd>Instead of displaying Matrix glyphs, display genetic code (guanine, adenine, thymine, and cytosine.)</dd> 
<dt><b>--clock<i></i></b></dt> 
<dd>Hide a clock displaying the current time somewhere in the glyphs.</dd> 
<dt><b>--timefmt<i> </i><i>strftime-string</i><i></i></b></dt> 
<dd>How to format the clock when <i>--clock</i> is specified. Default &quot; %l%M%p &quot;.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Less than 1 for slower, greater than 1 for faster. Default 1.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Just draw boxes instead of textured characters.</dd> 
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
<p><b>xmatrix</b>(6x), <b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2003 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 8-Jun-2003.</p>
