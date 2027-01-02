---
title: "flyingtoasters(6)"
name: "flyingtoasters"
section: "6"
letter: "f"
url: "/docs/linux/man/6-flyingtoasters/"
description: "flyingtoasters – 3d space-age jet-powered flying toasters (and toast)"
---

<p>flyingtoasters – 3d space-age jet-powered flying toasters (and toast)</p> <h2>SYNOPSIS</h2>
<pre><code>flyingtoasters [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed number] [--ntoasters number] [--nslices number] [--no-texture] [--no-fog] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a squadron of shiny 3D space-age jet-powered flying toasters, and associated toast, flying across your screen.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds.).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>How fast the toasters fly. Larger for faster. Default: 1.0.</dd> 
<dt><b>--ntoasters <i>number</i></b></dt> 
<dd>How many toasters to draw. Default 20.</dd> 
<dt><b>--nslices <i>number</i></b></dt> 
<dd>How many slices of toast to draw. Default 25.</dd> 
<dt><b>--no-texture</b></dt> 
<dd>Turn off texture mapping (for slow machines.)</dd> 
<dt><b>--no-fog</b></dt> 
<dd>Turn off fog (do not fade out distant toasters.)</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b>After</b>Dark</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
<p>The original After Dark flying toasters, with the fluffy white wings, were a trademark of Berkeley Systems. Berkeley Systems ceased to exist some time in 1998, having been gobbled up by Sierra Online, who were subsequently gobbled up by Flipside and/or Vivendi (it's hard to tell exactly what happened when.)</p>
<p>I doubt anyone even cares any more, but if they do, hopefully this homage, with the space-age 3D jet-plane toasters, will be considered different enough that whoever still owns the trademark to the fluffy-winged 2D bitmapped toasters won't get all huffy at us.</p> <h2>AUTHOR</h2>
<p>Code by Jamie Zawinski. Object models by Baconmonkey.</p>
