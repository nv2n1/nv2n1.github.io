---
title: "unknownpleasures(6)"
name: "unknownpleasures"
section: "6"
letter: "u"
url: "/docs/linux/man/6-unknownpleasures/"
description: "unknownpleasures – a waterfall graph of the signal from pulsar PSR B1919+21."
---

<p>unknownpleasures – a waterfall graph of the signal from pulsar PSR B1919+21.</p> <h2>SYNOPSIS</h2>
<pre><code>unknownpleasures [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--count number] [--speed number] [--resolution number] [--amplitude number] [--noise number] [--mask file] [--no-ortho] [--buzz] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>PSR B1919+21 (AKA CP 1919) was the first pulsar ever discovered: a spinning neutron star emitting a periodic lighthouse-like beacon. An illustration of the signal received from it was published in Scientific American in 1971, and later in The Cambridge Encyclopedia of Astronomy in 1977, where it was seen by Stephen Morris, the drummer of Joy Division, and was consequently appropriated by Peter Saville for the cover of the band's album &quot;Unknown Pleasures&quot;.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Animation speed. 2 for twice as fast, 0.5 for half as fast.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>Scanlines (vertical resolution). Default: 80.</dd> 
<dt><b>--resolution <i>number</i></b></dt> 
<dd>Horizontal Resolution, Default: 100.</dd> 
<dt><b>--amplitude <i>number</i></b></dt> 
<dd>Height of the waves, 0 - 1.0. Default: 0.13.</dd> 
<dt><b>--noise <i>number</i></b></dt> 
<dd>How noisy the signal is. 2 for twice as noisy, 0.5 for half as noisy.</dd> 
<dt><b>--mask <i>file</i></b></dt> 
<dd>Use the given image file as a clipping mask against the data. A high contrast image of around 256x256 works best. Signal peaks appear in the dark areas.</dd> 
<dt><b>--ortho | --no-ortho</b></dt> 
<dd>Whether to use an orthographic projection.</dd> 
<dt><b>--buzz | --no-buzz</b></dt> 
<dd>Whether each line should seethe with noise.</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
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
<p>Copyright © 2013-2018 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
