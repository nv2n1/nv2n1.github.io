---
title: "qix(6)"
name: "qix"
section: "6"
letter: "q"
url: "/docs/linux/man/6-qix/"
description: "qix – bounce colored lines around a window"
---

<p>qix – bounce colored lines around a window</p> <h2>SYNOPSIS</h2>
<pre><code>qix [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--segments int] [--spread pixels] [--size pixels] [--count int] [--color-shift degrees] [--delay usecs] [--random] [--linear] [--solid] [--hollow] [--xor] [--no-xor] [--transparent] [--non-transparent] [--additive] [--subtractive] [--poly int] [--gravity] [--no-gravity] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>qix</i> program bounces a series of line segments around its window. This is truly the swiss army chainsaw of qix programs. If you know of one with more display modes, I want to know about it.</p> <h2>OPTIONS</h2>
<p><i>qix</i> accepts the following options:</p>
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
<dt><b>--segments <i>integer</i></b></dt> 
<dd>How many line segments should be drawn. Default 50.</dd> 
<dt><b>--spread <i>integer</i></b></dt> 
<dd>How far apart the endpoints of one segment should be from the next. Default 8.</dd> 
<dt><b>--size <i>integer</i></b></dt> 
<dd>The maximum distance one endpoint of a segment is allowed to be from the opposite end of that segment. Default 0, meaning unlimited.</dd> 
<dt><b>--count <i>integer</i></b></dt> 
<dd>How many qixes to draw. Default 1.</dd> 
<dt><b>--color-shift <i>degrees</i></b></dt> 
<dd>If on a color display, the color of the line segments will cycle through the spectrum. This specifies how far the hue of each segment should be from the next, in degrees on the HSV wheel. Default 3.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 10000, or about 0.01 seconds.</dd> 
<dt><b>--random</b></dt> 
<dd>The <i>qix</i> will wander around the screen semi-randomly. This is the default.</dd> 
<dt><b>--linear</b></dt> 
<dd>The opposite of <i>--random</i>: the <i>qix</i> will travel in straight lines until it reaches a wall, and then it will bounce.</dd> 
<dt><b>--solid</b></dt> 
<dd>If this is specified, then the area between the line segments will be filled in with the appropriate color, instead of the <i>qix</i> simply being composed of one-pixel-wide line segments. This option looks really good in color.</dd> 
<dt><b>--hollow</b></dt> 
<dd>The opposite of <i>--solid</i>; this is the default.</dd> 
<dt><b>--xor</b></dt> 
<dd>If this is specified, then qix segments will be drawn and erased with xor, instead of being drawn in some color and erased in the background color. This implies <i>--mono</i>, in that only two colors can be used.</dd> 
<dt><b>--transparent</b></dt> 
<dd>If this is specified, and <i>--count</i> is greater than 1, then each qix will be drawn in one color, and when they overlap, the colors will be mixed. This looks best in conjunction with <i>--solid</i>.</dd> 
<dt><b>--non-transparent</b></dt> 
<dd>Turns off <i>--transparent</i>.</dd> 
<dt><b>--additive</b></dt> 
<dd>If <i>--transparent</i> is specified, then this option means that the colors will be mixed using an additive color model, as if the qixes were projected light. This is the default.</dd> 
<dt><b>--subtractive</b></dt> 
<dd>If <i>--transparent</i> is specified, then this option means that the colors will be mixed using a subtractive color model, as if the qixes were translucent filters.</dd> 
<dt><b>--poly <i>int</i></b></dt> 
<dd>How many vertices each qix-line should have: the default is 2, meaning the traditional qix line shape. Three will yield triangles, and so on.</dd> 
<dt><b>--gravity</b></dt> 
 
<dt><b>--no-gravity</b></dt> 
<dd>Whether there should be downward attraction. For example, the options <b>--gravity --linear</b> will make everything move in nice smooth parabolas. Gravity is off by default.</dd> 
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
<p>Copyright © 1992 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 13-aug-92.</p>
<p>Thanks to Ariel Scolnicov for the --poly and --gravity options.</p>
