---
title: "papercube(6)"
name: "papercube"
section: "6"
letter: "p"
url: "/docs/linux/man/6-papercube/"
description: "papercube – how to fold a glueless paper cube."
---

<p>papercube – how to fold a glueless paper cube.</p> <h2>SYNOPSIS</h2>
<pre><code>papercube [--display host:display.screen] [--visual visual] [--window] [--root] [--delay number] [--no-wander] [--spin 0] [--spin [XYZ]] [--spin Y] [--spin Z] [--spin XY] [--spin XZ] [--spin YZ] [--speed number] [--fps] [--wireframe]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a paper template that folds to make a cube.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds).</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the object should wander around the screen.</dd> 
<dt><b>--spin 0</b></dt> 
<dd>Don't rotate.</dd> 
<dt><b>--spin <i>[XYZ]</i></b></dt> 
<dd>Around which axes should the object spin?</dd> 
<dt><b>--spin Y</b></dt> 
<dd>Rotate around Y axis. Default.</dd> 
<dt><b>--spin Z</b></dt> 
<dd>Rotate around Z axis.</dd> 
<dt><b>--spin XY</b></dt> 
<dd>Rotate around X and Y axes.</dd> 
<dt><b>--spin XZ</b></dt> 
<dd>Rotate around X and Z axes.</dd> 
<dt><b>--spin YZ</b></dt> 
<dd>Rotate around Y and Z axes.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Animation speed. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Whether to show a frames-per-second display at the bottom of the screen.</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd>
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
<p>Copyright © 2023 by Ireneusz Szpilewski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Ireneusz Szpilewski and Jamie Zawinski.</p>
