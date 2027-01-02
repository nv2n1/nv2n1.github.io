---
title: "crackberg(6)"
name: "crackberg"
section: "6"
letter: "c"
url: "/docs/linux/man/6-crackberg/"
description: "crackberg – Lose your way wandering some height fields, and enjoy candy."
---

<p>crackberg – Lose your way wandering some height fields, and enjoy candy.</p> <h2>SYNOPSIS</h2>
<pre><code>crackberg [--root] [--window-id number] [--window] [--install] [--display host:display.screen] [--visual visual] [--window-id id] [--delay usecs] [--fps] [--crack] [--lit] [--boring] [--letterbox] [--flat] [--wire] [--nowater] [--visibility float] [--color string] [--nsubdivs integer]</code></pre><h2>DESCRIPTION</h2>
<p>Flies through height maps, optionally animating the instantiation and destruction of generated tiles; by default, tiles 'grow' into place (height gradually increased up to correct value). In windowed mode the following key controls are available:</p>
<dl> 
<dt><b>left, right</b></dt> 
<dd>Turn left and right.</dd> 
<dt><b>a,w,s,d</b></dt> 
<dd>Move left, forwards, backwards, and to the right, respectively.</dd> 
<dt><b>1,2</b></dt> 
<dd>Decrease and increase manual speed, respectively.</dd> 
<dt><b>Spacebar</b></dt> 
<dd>Return to automatic control.</dd>
</dl> <h2>OPTIONS</h2>
<p><i>crackberg</i> accepts the following options:</p>
<dl> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>Delay between frames; default 20000 (1/50th of a second).</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--crack</b></dt> 
<dd>Use all possible methods to animate tile instantiation.</dd> 
<dt><b>--boring</b></dt> 
<dd>Do not animate instatiation at all; use this to get standard landscape generator behavior.</dd> 
<dt><b>--letterbox</b></dt> 
<dd>Drawable window region has a 16:9 aspect ratio, regardless of actual window size.</dd> 
<dt><b>--lit</b></dt> 
<dd>Enable lighting.</dd> 
<dt><b>--flat</b></dt> 
<dd>Flat shading (OpenGL will use one color per primitive, rather than interpolating betwixt vertices).</dd> 
<dt><b>--wire</b></dt> 
<dd>Wireframe.</dd> 
<dt><b>--nowater</b></dt> 
<dd>Do not display 'water' (forces negative values to zero, and selects a different coloring method).</dd> 
<dt><b>--visibility <i>float</i></b></dt> 
<dd>Value in range [0.2,1.0] (default 0.6) specifying proportion of viewable XY plane which is to be drawn upon.</dd> 
<dt><b>--color <i>string</i></b></dt> 
<dd>Selects color scheme. Use with no or bogus argument for current list.</dd> 
<dt><b>--nsubdivs <i>integer</i></b></dt> 
<dd>Number of times to recursively subdivide each triangular tile. Each increment increases total triangles by a factor of 4; for instance the default setting 4 results in 256 triangles per tile.  </dd>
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
<p>Copyright © 2005 by Matus Telgarsky. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Matus Telgarsky &lt;catachresis@cmu.edu&gt;, 2005.</p>
