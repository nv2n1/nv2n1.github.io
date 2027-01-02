---
title: "polyhedra(6)"
name: "polyhedra"
section: "6"
letter: "p"
url: "/docs/linux/man/6-polyhedra/"
description: "polyhedra – draws the 80 uniform polyhedra and their duals"
---

<p>polyhedra – draws the 80 uniform polyhedra and their duals</p>  <h2>SYNOPSIS</h2>
<pre><code>polyhedra [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed float] [--duration seconds] [--no-wander] [--spin XYZ] [--wireframe] [--no-titles] [--which name] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This program renders 160 different 3D solids, and displays some information about each. A new solid is chosen every few seconds.</p>
<p>There are 75 uniform polyhedra, plus an inifinite number of prisms and antiprisms:</p>
<p> <br/> * Convex Uniform Polyhedra: <br/> * Platonic solids (5) <br/> * Archimedean solids (13) <br/> * Convex prisms and antiprisms (2 infinite families) <br/> * Nonconvex Uniform Polyhedra: <br/> * Kepler-Poinsot polyhedra (4) <br/> * Nonconvex uniform polyhedra (53) <br/> * Nonconvex prisms, antiprisms, and crossed antiprisms <br/> (3 infinite families)</p>
<p>Representative samples of the prism sets brings the total to 80 solids. Including the <i>dual</i> of each brings the total up to 160. (To create the &quot;dual&quot; of a polyhedron, faces are replaced with vertices, and vertices with faces.)</p> <h2>OPTIONS</h2>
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
<dd>Larger numbers mean run faster. Default: 1.0.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long before switching to a new polyhedron. Default 12 seconds.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the objects should wander around the screen.</dd> 
<dt><b>--spin [XYZ] | --no-spin</b></dt> 
<dd>Which axes, if any, to spin around on.</dd> 
<dt><b>--titles | --no-titles</b></dt> 
<dd>Whether to display text describing each object.</dd> 
<dt><b>--which <i>object-name</i></b></dt> 
<dd>Display only one particular object, identified by number, name, or Whthoff symbol.</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When running in a window, you can rotate the object with the mouse. Also, the following keystrokes are defined:</p>
<dl> 
<dt><b>SPC <i>or</i> TAB</b></dt> 
<dd>Select a new polyhedron at random.</dd> 
<dt><b>+ <i>or</i> &gt;</b></dt> 
<dd>Select the next-higher-numbered polyhedron.</dd> 
<dt><b>- <i>or</i> &lt;</b></dt> 
<dd>Select the next-lower-numbered polyhedron.</dd> 
<dt><b>ESC <i>or</i> ^C</b></dt> 
<dd>Quit.</dd>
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
<p>Copyright © 1991-2002 Dr. Zvi Har'El.</p>
<p>Copyright © 2004 Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Based on the program <i>kaleido</i> (&quot;Kaleidoscopic construction of uniform polyhedra&quot;), by Dr. Zvi Har'El &lt;rl@math.technion.ac.il&gt; <br/> https://web.archive.org/web/20040807023850/https%3A//www.math.technion.ac.il/kaleido/</p>
<p>Adapted for OpenGL and XScreenSaver by Jamie Zawinski, 2004.</p>
