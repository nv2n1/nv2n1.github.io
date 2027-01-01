---
title: "d.rast.num(1)"
name: "d-rast-num"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-rast-num/"
description: "d.rast.num – Overlays cell category values on a raster map displayed in the active graphics frame."
---

<p><i></i><b>d.rast.num</b> - Overlays cell category values on a raster map displayed in the active graphics frame.</p> <h2>KEYWORDS</h2>
<p>display, map annotations, raster</p> <h2>SYNOPSIS</h2>
<p>d.rast.num d.rast.num --help d.rast.num [-af] map=name [text_color=name] [grid_color=name] [precision=integer] [font=string] [path=name] [charset=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Align grids with raster cells</dd> 
<dt><b>-f</b></dt> 
<dd>Get text color from cell color value</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map</dd> 
<dt><b>text_color</b>=<i>name</i></dt> 
<dd>Text color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>grid_color</b>=<i>name</i></dt> 
<dd>Grid color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>gray</i></dd> 
<dt><b>precision</b>=<i>integer</i></dt> 
<dd>Number of significant digits (floating point only) <br/> Options: <i>0, 1, 2, 3, 4, 5, 6, 7, 8, 9</i> <br/> Default: <i>1</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font name</dd> 
<dt><b>path</b>=<i>name</i></dt> 
<dd>Path to font file</dd> 
<dt><b>charset</b>=<i>string</i></dt> 
<dd>Text encoding (only applicable to TrueType fonts)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.rast.num</i> overlays cell category values onto a raster map layer displayed on the user’s graphics monitor. Category values will be displayed in the text color given and scaled to fit within a single cell. A grid outlining each map cell will also be overlain in a user-specified color, unless it has been set to &quot;none&quot;.</p>
<p>If no grid color is given the default will be used. If no map layer is specified, the program will use whatever raster map layer is currently displayed in the active frame on the graphics monitor.</p>
<p>If the <b>-f</b> flag is given the displayed number will take on the color of the base map in that cell.</p> <h2>NOTES</h2>
<p>The user is advised to set the current region to a relatively small area (i.e., less than 100 rows by 100 columns); otherwise, the individual cells being displayed will be small and the category value associated with each will be difficult to see. No data cells are indicated with &quot;Null&quot;.</p> <h2>EXAMPLE</h2>
<p>Distance from the streams network (North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=streams_derived -p
r.grow.distance input=streams_derived distance=dist_from_streams
d.rast.num dist_from_streams -a
</pre><p><i>Euclidean distance from the streams network in meters (detail, numbers shown</i> <i>with d.rast.num)</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.frame,</i> <i>d.grid,</i> <i>d.rast,</i> <i>d.rast.arrow,</i> <i>d.rast.edit,</i> <i>g.region,</i> <i>r.slope.aspect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Raghavan Srinivasan, and Chris Rewerts, <br/> Agricultural Engineering, Purdue University</p> <h2>SOURCE CODE</h2>
<p>Available at: d.rast.num source code (history)</p>
<p>Latest change: Thursday May 08 14:17:52 2025 in commit: 3caa352f78f86a51ca463a6f1ba7ffe3db9771df</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
