---
title: "d.erase(1)"
name: "d-erase"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-erase/"
description: "d.erase – Erases the contents of the active graphics display frame with user defined color."
---

<p><i></i><b>d.erase</b> - Erases the contents of the active graphics display frame with user defined color.</p> <h2>KEYWORDS</h2>
<p>display, graphics, monitors</p> <h2>SYNOPSIS</h2>
<p>d.erase d.erase --help d.erase [-f] [bgcolor=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Remove all frames and erase the screen</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>white</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.erase</i> erases the contents of the active graphics frame, and replaces it with the color black (by default) or by whatever color is specified by the user.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.mon,</i> <i>d.redraw,</i> <i>d.rast,</i> <i>d.vect</i> <i></i></p> <h2>AUTHOR</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.erase source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
