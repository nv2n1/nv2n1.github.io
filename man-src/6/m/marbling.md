---
title: "marbling(6)"
name: "marbling"
section: "6"
letter: "m"
url: "/docs/linux/man/6-marbling/"
description: "marbling – Marble-like or cloud-like patterns."
---

<p>marbling – Marble-like or cloud-like patterns.</p> <h2>SYNOPSIS</h2>
<pre><code>marbling [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--scale number] [--iterations number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This generates a random field with Perlin Noise, then permutes it with Fractal Brownian Motion to create images that somewhat resemble clouds, or the striations in marble, depending on the parameters selected and the colors chosen.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds).</dd> 
<dt><b>--scale <i>number</i></b></dt> 
<dd>Scale.	1 - 30. Default: 10.</dd> 
<dt><b>--iterations <i>number</i></b></dt> 
<dd>Complexity. 1 - 20. Default: 5.</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Whether to show a frames-per-second display at the bottom of the screen.</dd>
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
<p>Copyright © 2021 by Jamie Zawinski and Dave Odell. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski and Dave Odell.</p>
