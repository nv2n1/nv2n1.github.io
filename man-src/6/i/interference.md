---
title: "interference(6)"
name: "interference"
section: "6"
letter: "i"
url: "/docs/linux/man/6-interference/"
description: "interference – decaying sinusoidal waves"
---

<p>interference – decaying sinusoidal waves</p> <h2>SYNOPSIS</h2>
<pre><code>interference [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--count number] [--gridsize number] [--delay number] [--speed number] [--radius number] [--ncolors number] [--color-shift number] [--hue number] [--no-db] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Another color-field hack, this one works by computing decaying sinusoidal waves, and allowing them to interfere with each other as their origins move.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of Waves. 0 - 20. Default: 3.</dd> 
<dt><b>--gridsize <i>number</i></b></dt> 
<dd>Magnification.	1 - 20. Default: 2.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds.).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Wave Speed. 1 - 100. Default: 30.</dd> 
<dt><b>--radius <i>number</i></b></dt> 
<dd>Wave Size. 50 - 1500.	Default: 800.</dd> 
<dt><b>--ncolors <i>number</i></b></dt> 
<dd>Number of Colors. Default: 192.</dd> 
<dt><b>--color-shift <i>number</i></b></dt> 
<dd>Color Contrast. 0 - 100. Default: 60.</dd> 
<dt><b>--hue <i>number</i></b></dt> 
<dd>Hue of the base color (0-360, as in HSV space.) Default 0, meaning random.</dd> 
<dt><b>--db | --no-db</b></dt> 
<dd>Whether to double buffer.</dd> 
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
<p>Copyright © 2002 by Hannu Mallat. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Hannu Mallat.</p>
