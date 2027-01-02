---
title: "nerverot(6)"
name: "nerverot"
section: "6"
letter: "n"
url: "/docs/linux/man/6-nerverot/"
description: "nerverot – induces edginess in the viewer"
---

<p>nerverot – induces edginess in the viewer</p> <h2>SYNOPSIS</h2>
<pre><code>nerverot [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--db] [--no-db] [--colors integer] [--delay microseconds] [--count integer] [--line-width integer] [--event-chance fraction] [--iter-amt fraction] [--nervousness fraction] [--max-nerve-radius fraction] [--min-radius integer] [--max-radius integer] [--min-scale fraction] [--max-scale fraction] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The goal of <i>nerverot</i> is to be interesting and compelling to watch, yet induce a state of nervous edginess in the viewer. This manpage describes v1.3 of the program.</p> <h2>OPTIONS</h2>
<p><i>nerverot</i> accepts the following options:</p>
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
<dd>Which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--db</b></dt> 
<dd><b>--no-db</b> Use double-buffering (or not, respectively). Double-buffering may make things look better for larger line widths and/or larger numbers of blots, but &quot;better&quot; may equate to yielding less of the desired edginess effect. You'll be calmer after watching the double-buffered variant; you're more likely to go into epileptic fits with it off. Hence, it is off (false) by default, resource <i>doubleBuffer</i>.</dd> 
<dt><b>--colors <i>integer</i></b></dt> 
<dd>How many colors should be used (if possible). The colors form a smooth ramp between two randomly-chosen colors. Defaults to 4, resource <i>colors</i>.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>The interframe delay, in microseconds. Defaults to 10000, resource <i>delay</i>.</dd> 
<dt><b>--max-iters <i>integer</i></b></dt> 
<dd>The maximum number of iterations (frames) before a new model is generated. The actual number of iterations per model is a random number between 1 and this value. Defaults to 1200, resource <i>maxIters</i>.</dd> 
<dt><b>--count <i>integer</i></b></dt> 
<dd>How many &quot;blots&quot; to draw at a time. This number may be rounded down to fit the particularly chosen model, and has a fixed minimum per-model. Defaults to 250, resource <i>count</i>.</dd> 
<dt><b>--line-width <i>integer</i></b></dt> 
<dd>The width of the lines to draw. 0 means an optimized pixel-thick line. Defaults to 0, resource <i>lineWidth</i>.</dd> 
<dt><b>--event-chance <i>fraction</i></b></dt> 
<dd>The chance, per iteration, for a life-altering event to occur (such as picking a new rotation target), in the range 0..1. Defaults to 0.2, resource <i>eventChance</i>.</dd> 
<dt><b>--iter-amt <i>fraction</i></b></dt> 
<dd>The fraction of movement towards a target (such as rotation angle or scale) that happens per iteration, in the range 0..1. Defaults to 0.01, resource <i>iterAmt</i>.</dd> 
<dt><b>--nervousness <i>fraction</i></b></dt> 
<dd>How nervous the drawing is, in the range 0..1. This is how jumpy the points on each blot are. Defaults to 0.3, resource <i>nervousness</i>.</dd> 
<dt><b>--max-nerve-radius <i>fraction</i></b></dt> 
<dd>The maximum radius of blot nervousness, as a fraction of the radius of the blot, in the range 0..1. Defaults to 0.7, resource <i>maxNerveRadius</i>.</dd> 
<dt><b>--min-radius <i>integer</i></b></dt> 
<dd>The minimum radius for a blot, in the range 1..100. Defaults to 3, resource <i>minRadius</i>.</dd> 
<dt><b>--max-radius <i>integer</i></b></dt> 
<dd>The maximum radius for a blot, in the range 1..100. Defaults to 25, resource <i>maxRadius</i>.</dd> 
<dt><b>--min-scale <i>fraction</i></b></dt> 
<dd>The minimum overall scale of drawing, as a fraction of <i>min(windowHeight,windowWidth)</i>, in the range 0..10. Defaults to 0.6, resource <i>minScale</i>.</dd> 
<dt><b>--max-scale <i>fraction</i></b></dt> 
<dd>The maximum overall scale of drawing, as a fraction of <i>min(windowHeight,windowWidth)</i>, in the range 0..10. Defaults to 1.75, resource <i>maxScale</i>.</dd> 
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
</dl> <h2>X RESOURCES</h2>
<p>There are resource equivalents for each option, noted above.</p> <h2>BUGS</h2>
<p><i>nerverot</i> should have more models.</p>
<dl> 
<dt>XDBE should be detected and used, if available.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2001 by Dan Bornstein. All rights reserved.</p>
<p>Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Dan Bornstein &lt;danfuzz@milk.com&gt;.</p>
