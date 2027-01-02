---
title: "fluidballs(6)"
name: "fluidballs"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fluidballs/"
description: "fluidballs – the physics of bouncing balls."
---

<p>fluidballs – the physics of bouncing balls.</p> <h2>SYNOPSIS</h2>
<pre><code>fluidballs [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--count number] [--size number] [--gravity number] [--wind number] [--elasticity number] [--delay number] [--nonrandom] [--no-shake] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Models the physics of bouncing balls, or of particles in a gas or fluid, depending on the settings. If &quot;Shake Box&quot; is selected, then every now and then, the box will be rotated, changing which direction is down (in order to keep the settled balls in motion.)</p> <h2>OPTIONS</h2>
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
<dd>How many balls to display. Default: 300.</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Maximum size of each ball. Default: 25.</dd> 
<dt><b>--gravity <i>number</i></b></dt> 
<dd>Coefficient of gravity. Useful values are &lt; 0.1. Default: 0.01.</dd> 
<dt><b>--wind <i>number</i></b></dt> 
<dd>Wind. Useful values are &lt; 0.1. Default: 0.00.</dd> 
<dt><b>--elasticity <i>number</i></b></dt> 
<dd>Coefficient of elasticity. Useful values are 0.2 to 1.0. Default: 0.97. Lower numbers make less bouncy balls.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
<dt><b>--nonrandom</b></dt> 
<dd>Make all balls be the same size.</dd> 
<dt><b>--no-nonrandom</b></dt> 
<dd>Make the balls be random sizes. Default.</dd> 
<dt><b>--shake | --no-shake</b></dt> 
<dd>Whether to shake the box if the system seems to have settled down. &quot;Shake&quot; means &quot;change the direction of Down.&quot;</dd> 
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
<p>Copyright © 2002 by Peter Birtles and Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Peter Birtles, Jamie Zawinski, and Steven Barker.</p>
