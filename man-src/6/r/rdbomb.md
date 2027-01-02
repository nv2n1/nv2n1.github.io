---
title: "rdbomb(6)"
name: "rdbomb"
section: "6"
letter: "r"
url: "/docs/linux/man/6-rdbomb/"
description: "rd-bomb – reaction/diffusion textures"
---

<p>rd-bomb – reaction/diffusion textures</p> <h2>SYNOPSIS</h2>
<pre><code>rd-bomb [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--install] [--visual visual] [--width n] [--height n] [--reaction n] [--diffusion n] [--size f] [--speed f] [--delay millisecs] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rd-bomb</i> program draws reaction/diffusion textures.</p> <h2>OPTIONS</h2>
<p>If one of the reaction, diffusion, radius, and palette options is set to a negative value, then that option will be set to a random appropriate value.</p>
<p>Be sure to try &quot;-speed 1 -size 0.1 -epoch 3000&quot;.</p>
<p><i>rd-bomb</i> accepts the following options:</p>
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
<dt><b>--width <i>n</i></b></dt> 
 
<dt><b>--height <i>n</i></b></dt> 
<dd>Specify the size of the tile, in pixels.</dd> 
<dt><b>--reaction <i>n</i></b></dt> 
 
<dt><b>--diffusion <i>n</i></b></dt> 
<dd>These are constants in the equations that effect its visual nature. Each may be one of 0, 1, or 2. Default is -1: these constants are chosen randomly.</dd> 
<dt><b>--radius <i>n</i></b></dt> 
<dd>Size of the seed.</dd> 
<dt><b>--size <i>f</i></b></dt> 
<dd>What fraction of the window is actively drawn, a floating point number between 0 (exclusive) and 1 (inclusive). Default is 1.0.</dd> 
<dt><b>--speed <i>f</i></b></dt> 
<dd>When a fraction of the screen is active, the active area moves at this rate (a floating point number). Default is zero. Suggested value: 1.0.</dd> 
<dt><b>--delay <i>millisecs</i></b></dt> 
<dd>How many milliseconds to delay between frames; default 1, or about 1/1000th of a second.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>HISTORY</h2>
<p>The code is derived from the 'd' mode of the &quot;Bomb&quot; visual musical instrument, also by Scott Draves. The equations come from Xmorphia, which is based on a version of the Gray-Scott model taken from:</p>
<p>John E. Pearson &quot;Complex Patterns in a Simple System&quot; <br/> Science, 261,189, 9 July 1993.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://scottdraves.com/bomb.html <br/> https://web.archive.org/web/19981206145216/http%3A//www.ccsf.caltech.edu/ismap/image.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997 by Scott Draves.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Scott Draves &lt;spot@cs.cmu.edu&gt;, Sep 1997</p>
