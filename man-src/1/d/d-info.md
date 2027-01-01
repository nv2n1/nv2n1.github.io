---
title: "d.info(1)"
name: "d-info"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-info/"
description: "d.info – Displays information about the active display monitor. Display monitors are maintained by d.mon."
---

<p><i></i><b>d.info</b> - Displays information about the active display monitor. <br/> Display monitors are maintained by d.mon.</p> <h2>KEYWORDS</h2>
<p>display, graphics, monitors</p> <h2>SYNOPSIS</h2>
<p>d.info d.info --help d.info [-rdfebg] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Display screen rectangle (left, right, top, bottom)</dd> 
<dt><b>-d</b></dt> 
<dd>Display screen dimensions (width, height)</dd> 
<dt><b>-f</b></dt> 
<dd>Display active frame rectangle</dd> 
<dt><b>-e</b></dt> 
<dd>Display frame dimensions (width, height)</dd> 
<dt><b>-b</b></dt> 
<dd>Display screen rectangle of current region</dd> 
<dt><b>-g</b></dt> 
<dd>Display geographic coordinates and resolution of entire frame</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.info</i> displays information about the active display monitor. Display monitors are maintained by <i>d.mon</i>.</p> <h2>EXAMPLES</h2>
<pre>d.mon start=cairo
d.info -r
rectangle: 0.000000 640.000000 0.000000 480.000000
</pre> <h2>NOTES</h2>
<p>Units are screen pixels (except for <b>-g</b> flag where map units are used). <br/> Where two numbers are given the format is: width, height. <br/> Where four numbers are given the format is: left, right, top, bottom.</p>
<p>Note: GRASS display pixel coordinates are measured from the top left.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.mon,</i> <i>d.vect,</i> <i>d.rast</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: d.info source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
