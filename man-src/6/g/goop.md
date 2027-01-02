---
title: "goop(6)"
name: "goop"
section: "6"
letter: "g"
url: "/docs/linux/man/6-goop/"
description: "goop – squishy transparent oil and bubble screenhack"
---

<p>goop – squishy transparent oil and bubble screenhack</p> <h2>SYNOPSIS</h2>
<pre><code>goop [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--transparent] [--non-transparent] [--additive] [--subtractive] [--xor] [--no-xor] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>goop</i> program draws a simulation of bubbles in layers of overlapping multicolored translucent fluid.</p> <h2>OPTIONS</h2>
<p><i>goop</i> accepts the following options:</p>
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
<dt><b>--count <i>integer</i></b></dt> 
<dd>How many bubbles to draw per layer. Default: random.</dd> 
<dt><b>--planes <i>integer</i></b></dt> 
<dd>How many planes to draw. Default: random, based on screen depth.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 12000, or about 0.012 seconds.</dd> 
<dt><b>--transparent</b></dt> 
<dd>If <i>--layers</i> is greater than 1, then each layer will be drawn in one color, and when they overlap, the colors will be mixed. This is the default.</dd> 
<dt><b>--non-transparent</b></dt> 
<dd>Turns off <i>--transparent</i>.</dd> 
<dt><b>--additive</b></dt> 
<dd>If <i>--transparent</i> is specified, then this option means that the colors will be mixed using an additive color model, as if the blobs were projected light. This is the default.</dd> 
<dt><b>--subtractive</b></dt> 
<dd>If <i>--transparent</i> is specified, then this option means that the colors will be mixed using a subtractive color model, as if the blobs were translucent filters.</dd> 
<dt><b>--xor</b></dt> 
<dd>Draw with xor instead of the other color tricks.</dd> 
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
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 11-Jun-97.</p>
