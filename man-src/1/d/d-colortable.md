---
title: "d.colortable(1)"
name: "d-colortable"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-colortable/"
description: "d.colortable – Displays the color table associated with a raster map layer."
---

<p><i></i><b>d.colortable</b> - Displays the color table associated with a raster map layer.</p> <h2>KEYWORDS</h2>
<p>display, raster, color table</p> <h2>SYNOPSIS</h2>
<p>d.colortable d.colortable --help d.colortable [-n] map=name [color=name] [lines=integer] [columns=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Do not draw a collar showing the NULL color in FP maps</dd> 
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
<dd>Name of raster map whose color table is to be displayed</dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Color of lines separating the colors of the color table <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>white</i></dd> 
<dt><b>lines</b>=<i>integer</i></dt> 
<dd>Number of lines to appear in the color table <br/> Options: <i>1-1000</i></dd> 
<dt><b>columns</b>=<i>integer</i></dt> 
<dd>Number of columns to appear in the color table <br/> Options: <i>1-1000</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.colortable</i> is used to display the color table associated with a raster map in the active frame on the graphics monitor. The <b>map</b> name should be an available raster map in the user’s current mapset search path and location.</p>
<p>If the <i>values</i> of both <b>lines</b> and <b>columns</b> are not specified by the user, <i>d.colortable</i> divides the active frame equally among the number of categories present in the named raster map. If one option is specified, the other is automatically set to accommodate all categories. If both are specified, as many categories as possible are displayed.</p>
<p>If the user specifies the name of a map on the command line but does not specify the values of other parameters, parameter default values will be used. Alternately, if the user types simply <i>d.colortable</i> on the command line without any program arguments, the program will prompt the user for parameter settings using the standard GRASS parser interface.</p> <h2>EXAMPLE</h2>
<p>The user running the command: <br/>
</p>
<pre>d.colortable map=soils color=red lines=1 columns=3
</pre>
<p>would see the active graphics frame divided into three columns extending the full frame height. The lines dividing the color table associated with the <i>soils</i> map would be displayed in red. The user would see, at most, only three of the colors from the <i>soils</i> color table displayed in the active frame (because the user requested that this frame be divided into three sections).</p> <h2>NOTES</h2>
<p>If the user wishes to display the entire color table associated with a map, the user should either stipulate a number of lines (rows) and columns (cols) sufficient to accommodate the number of categories in the map’s color table, or fail to assign values to one or both of <b>lines</b> and/or <b>columns</b>. If the user runs <i>d.colortable</i> using the default number of lines and columns (the full graphics frame), all categories from the map’s color table will be displayed. However, if the user requests that the color table associated with a map which has 10 data categories be displayed in a graphics frame with only 3 lines (rows) and 2 columns (a total of six cells), only six of the ten map categories will be displayed.</p>
<p>The user should run <i>d.erase</i> between runs of <i>d.colortable</i> to avoid confusion.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.erase,</i> <i>d.legend,</i> <i>d.rast</i> <i></i></p> <h2>AUTHOR</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.colortable source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
