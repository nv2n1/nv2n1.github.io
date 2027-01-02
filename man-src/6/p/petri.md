---
title: "petri(6)"
name: "petri"
section: "6"
letter: "p"
url: "/docs/linux/man/6-petri/"
description: "petri – simulates mold growing in a petri dish"
---

<p>petri – simulates mold growing in a petri dish</p> <h2>SYNOPSIS</h2>
<pre><code>petri [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--delay microseconds] [--size integer] [--mem-throttle amount] [--count integer] [--originalcolors] [--diaglim real] [--anychan real] [--minorchan real] [--instantdeathchan real] [--minlifespeed real] [--maxlifespeed real] [--mindeathspeed real] [--maxdeathspeed real] [--minlifespan integer] [--maxlifespan integer] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p><i>petri</i> simulates mold growing in a petri dish via a state-heavy grid of automata (vaguely like Conway's Life, only with much more state per cell).</p> <h2>OPTIONS</h2>
<p><i>petri</i> accepts the following options:</p>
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
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>The interframe delay, in microseconds. Defaults to 10000, resource <i>delay</i>.</dd> 
<dt><b>--size <i>integer</i></b></dt> 
<dd>The size of a cell in pixels. Defaults to 4, resource <i>size</i>.</dd> 
<dt><b>--mem-throttle <i>amount</i></b></dt> 
<dd>The maximum amount of memory to consume, specified either in megabytes (suffix &quot;M&quot;), kilobytes (suffix &quot;K&quot;), or bytes (sans suffix). In order to meet the memory requirement, the cell size may be increased. Defaults to 22M, resource <i>memThrottle</i>.</dd> 
<dt><b>--count <i>integer</i></b></dt> 
<dd>How many different varieties of mold to grow (including Black Death). Defaults to 8, resource <i>count</i>.</dd> 
<dt><b>--originalcolors</b></dt> 
<dd>If specified, indicates that the colors used should be the artist's original choices (a fixed set of primary and secondary colors). In this case, count must be 8 or less. Defaults to not specified (i.e., false), resource <i>originalcolors</i>.</dd> 
<dt><b>--diaglim <i>real</i></b></dt> 
<dd>The age limit for diagonal growth as a multiplier of orthogonal growth (range 1..2). 1 means square growth, 1.414 (i.e., <i>sqrt(2)</i>) means approximately circular growth, 2 means diamond growth. Defaults to 1.414, resource <i>diaglim</i>.</dd> 
<dt><b>--anychan <i>real</i></b></dt> 
<dd>The chance (range 0..1) that at each iteration, one or more new cells will be born. Defaults to 0.0015, resource <i>anychan</i>.</dd> 
<dt><b>--minorchan <i>real</i></b></dt> 
<dd>The chance (range 0..1) that, given that new cells will be born, that only two will be added (hence being a minor cell birth event). Defaults to 0.5, resource <i>minorchan</i>.</dd> 
<dt><b>--instantdeathchan <i>real</i></b></dt> 
<dd>The chance (range 0..1) that, given that death and destruction will happen, that instead of using Black Death cells, death will come instantaneously. Defaults to 0.2, resource <i>instantdeathchan</i>.</dd> 
<dt><b>--minlifespeed <i>real</i></b></dt> 
<dd>The minimum speed for living cells as a fraction of the maximum possible speed (range 0..1). Defaults to 0.04, resource <i>minlifespeed</i>.</dd> 
<dt><b>--maxlifespeed <i>real</i></b></dt> 
<dd>The maximum speed for living cells as a fraction of the maximum possible speed (range 0..1). Defaults to 0.13, resource <i>maxlifespeed</i>.</dd> 
<dt><b>--mindeathspeed <i>real</i></b></dt> 
<dd>The minimum speed for Black Death cells as a fraction of the maximum possible speed (range 0..1). Defaults to 0.42, resource <i>mindeathspeed</i>.</dd> 
<dt><b>--maxdeathspeed <i>real</i></b></dt> 
<dd>The maximum speed for Black Death cells as a fraction of the maximum possible speed (range 0..1). Defaults to 0.46, resource <i>maxdeathspeed</i>.</dd> 
<dt><b>--minlifespan <i>integer</i></b></dt> 
<dd>The minimum lifespan for a colony, in iterations, before Black Death comes. Defaults to 500, resource <i>minlifespan</i>.</dd> 
<dt><b>--maxlifespan <i>integer</i></b></dt> 
<dd>The maximum lifespan for a colony, in iterations, before Black Death comes. Defaults to 1500, resource <i>maxlifespan</i>.</dd> 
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
<p>There are no known bugs in <i>petri</i> as of this writing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992-2000 by Dan Bornstein.</p>
<p>Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Dan Bornstein &lt;danfuzz@milk.com&gt;, 06-Jul-2000.</p>
