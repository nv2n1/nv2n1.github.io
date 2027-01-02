---
title: "cubicgrid(6)"
name: "cubicgrid"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cubicgrid/"
description: "cubicgrid – rotating 3D lattice seen from inside"
---

<p>cubicgrid – rotating 3D lattice seen from inside</p> <h2>SYNOPSIS</h2>
<pre><code>cubicgrid [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--install] [--delay microseconds] [--mono] [--speed number] [--zoom number] [--ticks number] [--bigdots] [--fps] [--symmetry crystalographic symmetry]</code></pre><h2>DESCRIPTION</h2>
<p>This program shows the view of an observer located inside a set of points arranged to a 3D lattice. As the lattice rotates, various view-throughs appear and evolve. A simple idea with interesting results.</p> <h2>OPTIONS</h2>
<p><i>cubicgrid</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How long to pause between frames. Default is 20000, or 0.02 second.</dd> 
<dt><b>--mono</b></dt> 
<dd>Draw in black and white. If not used, a fixed all-color scheme is chosen.</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>The maximum speed of the rotation. The actual speed and axis change smoothly for better effect. 0.5 - 10. The default is 1.0.</dd> 
<dt><b>--zoom <i>number</i></b></dt> 
<dd>Size of the lattice. Ideally it should fill all the screen, but one may find other values also interesting. 5 - 50. The default of 20 should do for common screen aspect ratios.</dd> 
<dt><b>--ticks <i>number</i></b></dt> 
<dd>The count of points drawn along every axis. 10 - 100. The default is 30.</dd> 
<dt><b>--bigdots</b></dt> 
<dd>Draw the points twice as big.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--symmetry <i>Symmetry</i></b></dt> 
<dd>Which crystalographic symmetry system to use. One of &quot;auto&quot;, &quot;cubic&quot;, or &quot;hexagonal&quot;. &quot;auto&quot; will randomly select between symmetry systems.</dd>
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
<p>Copyright © 2007 by Vasek Potocek. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Vasek Potocek &lt;vasek.potocek@post.cz&gt;, Dec-28-07.</p>
