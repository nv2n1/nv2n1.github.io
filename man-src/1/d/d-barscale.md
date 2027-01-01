---
title: "d.barscale(1)"
name: "d-barscale"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-barscale/"
description: "d.barscale – Displays a barscale on the graphics monitor."
---

<p><i></i><b>d.barscale</b> - Displays a barscale on the graphics monitor.</p> <h2>KEYWORDS</h2>
<p>display, cartography</p> <h2>SYNOPSIS</h2>
<p>d.barscale d.barscale --help d.barscale [-ftn] [style=string] [at=x,y] [length=integer] [units=string] [label=string] [segment=integer] [color=name] [bgcolor=name] [text_position=string] [width_scale=float] [font=string] [fontsize=float] [path=name] [charset=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Use feet/miles instead of meters</dd> 
<dt><b>-t</b></dt> 
<dd>Draw the scale bar without text</dd> 
<dt><b>-n</b></dt> 
<dd>Display north-arrow symbol.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>style</b>=<i>string</i></dt> 
<dd>Type of barscale to draw <br/> Options: <i>classic, line, solid, hollow, full_checker, part_checker, mixed_checker, tail_checker, up_ticks, down_ticks, both_ticks, arrow_ends</i> <br/> Default: <i>classic</i> <br/> <b> classic</b>: Classic style <br/> <b> line</b>: Line style <br/> <b> solid</b>: Solid style <br/> <b> hollow</b>: Hollow style <br/> <b> full_checker</b>: Full checker style <br/> <b> part_checker</b>: Part checker style <br/> <b> mixed_checker</b>: Mixed checker style <br/> <b> tail_checker</b>: Tail checker style <br/> <b> up_ticks</b>: Up ticks style <br/> <b> down_ticks</b>: Down ticks style <br/> <b> both_ticks</b>: Both ticks style <br/> <b> arrow_ends</b>: Arrow ends style</dd> 
<dt><b>at</b>=<i>x,y</i></dt> 
<dd>Screen coordinates of the rectangle’s top-left corner <br/> (0,0) is lower-left of the display frame <br/> Options: <i>0-100</i> <br/> Default: <i>0.0,10.0</i></dd> 
<dt><b>length</b>=<i>integer</i></dt> 
<dd>Length of barscale in map units <br/> Options: <i>0-</i> <br/> Default: <i>0</i></dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Barscale units to display <br/> Options: <i>meters, kilometers, feet, miles</i></dd> 
<dt><b>label</b>=<i>string</i></dt> 
<dd>Custom label of unit</dd> 
<dt><b>segment</b>=<i>integer</i></dt> 
<dd>Number of segments <br/> Options: <i>1-100</i> <br/> Default: <i>10</i></dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Bar scale and text color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color (drawn behind the bar) <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>white</i></dd> 
<dt><b>text_position</b>=<i>string</i></dt> 
<dd>Text position <br/> Options: <i>under, over, left, right</i> <br/> Default: <i>right</i></dd> 
<dt><b>width_scale</b>=<i>float</i></dt> 
<dd>Scale factor to change bar width <br/> Options: <i>0.5-100</i> <br/> Default: <i>1</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font name</dd> 
<dt><b>fontsize</b>=<i>float</i></dt> 
<dd>Font size <br/> Options: <i>1-360</i> <br/> Default: <i>12</i></dd> 
<dt><b>path</b>=<i>name</i></dt> 
<dd>Path to font file</dd> 
<dt><b>charset</b>=<i>string</i></dt> 
<dd>Text encoding (only applicable to TrueType fonts)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.barscale</i> displays a barscale on the graphics monitor at the given screen coordinates. If no coordinates are given it will draw the barscale in the bottom left of the display.</p>
<p>The barscale can drawn in a number of styles (see <b>style</b> parameter for their previews).</p> <h2>NOTE</h2>
<p><i>d.barscale</i> will not work with Lat/Lon coordinate reference system as the horizontal scale distance changes with latitude. Try <i>d.grid</i> instead.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.graph,</i> <i>d.grid,</i> <i>d.legend,</i> <i>d.northarrow,</i> <i>g.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Unknown, from USACE/CERL. <br/> Major rewrite for GRASS 7 by Hamish Bowman</p> <h2>SOURCE CODE</h2>
<p>Available at: d.barscale source code (history)</p>
<p>Latest change: Thursday May 08 14:17:52 2025 in commit: 3caa352f78f86a51ca463a6f1ba7ffe3db9771df</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
