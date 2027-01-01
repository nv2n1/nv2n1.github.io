---
title: "d.histogram(1)"
name: "d-histogram"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-histogram/"
description: "d.histogram – Displays a histogram in the form of a pie or bar chart for a user-specified raster map."
---

<p><i></i><b>d.histogram</b> - Displays a histogram in the form of a pie or bar chart for a user-specified raster map.</p> <h2>KEYWORDS</h2>
<p>display, histogram, statistics</p> <h2>SYNOPSIS</h2>
<p>d.histogram d.histogram --help d.histogram [-nc] map=name [style=string] [color=name] [bgcolor=name] [nsteps=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Display information for null cells</dd> 
<dt><b>-c</b></dt> 
<dd>Report for ranges defined in cats file (fp maps only)</dd> 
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
<dd>Raster map for which histogram will be displayed</dd> 
<dt><b>style</b>=<i>string</i></dt> 
<dd>Indicate if a pie or bar chart is desired <br/> Options: <i>pie, bar</i> <br/> Default: <i>bar</i></dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Color for text and axes <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>white</i></dd> 
<dt><b>nsteps</b>=<i>integer</i></dt> 
<dd>Number of steps to divide the data range into (fp maps only) <br/> Default: <i>255</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.histogram</i> displays the category-value distribution for a user-specified raster map layer, in the form of a bar chart or a pie chart. The display will be displayed in the active display frame on the graphics monitor, using the colors in the raster map layer’s color table. The program determines the raster map’s category value distribution by counting cells.</p> <h2>NOTES</h2>
<p><i>d.histogram</i> respects the current geographic region settings and the current raster mask (if mask is active).</p>
<p><i>d.histogram</i> uses the colors in the map’s color look-up table (i.e., the map’s <i>colr</i> or <i>colr2</i> file).</p> <h2>EXAMPLES</h2>
<p>Running the command below will generate the bar graph shown in the figure: <br/>
</p>
<pre>g.region raster=elevation -p
d.mon wx0
d.histogram map=elevation
</pre><p><i>Figure: Bar graph histogram for elevation map</i></p>
<p>Running the command below will generate the pie graph shown in the figure: <br/>
</p>
<pre>g.region raster=landuse96_28m -p
d.histogram map=landuse96_28m style=pie
</pre><p><br/>
<i>Figure: Pie graph histogram for landuse map</i></p><h2>SEE ALSO</h2>
<p><i></i> <i>d.colortable,</i> <i>d.frame,</i> <i>d.graph,</i> <i>d.linegraph,</i> <i>d.mon,</i> <i>d.polar,</i> <i>g.region,</i> <i>r.stats</i> <i></i></p> <h2>AUTHOR</h2>
<p>Dave Johnson <br/> DBA Systems, Inc. <br/> 10560 Arrowhead Drive <br/> Fairfax, Virginia 22030</p> <h2>SOURCE CODE</h2>
<p>Available at: d.histogram source code (history)</p>
<p>Latest change: Friday Sep 05 13:38:04 2025 in commit: 6112ef0fc4c12145eb4ef69e842c77f9bbd7308e</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
