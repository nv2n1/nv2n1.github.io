---
title: "d.rast.arrow(1)"
name: "d-rast-arrow"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-rast-arrow/"
description: "d.rast.arrow – Draws arrows representing cell aspect direction for a raster map containing aspect data."
---

<p><i></i><b>d.rast.arrow</b> - Draws arrows representing cell aspect direction for a raster map containing aspect data.</p> <h2>KEYWORDS</h2>
<p>display, map annotations, raster, arrow</p> <h2>SYNOPSIS</h2>
<p>d.rast.arrow d.rast.arrow --help d.rast.arrow [-a] map=name [type=string] [color=name] [grid_color=name] [null_color=name] [unknown_color=name] [skip=integer] [magnitude_map=string] [scale=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Align grids with raster cells</dd> 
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
<dd>Name of raster aspect map to be displayed</dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of existing raster aspect map <br/> Options: <i>grass, compass, drainage, agnps, answers, terraflow</i> <br/> Default: <i>grass</i></dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Color for drawing arrows <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>green</i></dd> 
<dt><b>grid_color</b>=<i>name</i></dt> 
<dd>Color for drawing drawing grid <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>gray</i></dd> 
<dt><b>null_color</b>=<i>name</i></dt> 
<dd>Color for drawing null values (X symbol) <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>black</i></dd> 
<dt><b>unknown_color</b>=<i>name</i></dt> 
<dd>Color for showing unknown information (? symbol) <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>red</i></dd> 
<dt><b>skip</b>=<i>integer</i></dt> 
<dd>Draw arrow every Nth grid cell <br/> Default: <i>1</i></dd> 
<dt><b>magnitude_map</b>=<i>string</i></dt> 
<dd>Raster map containing values used for arrow length</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale factor for arrows (magnitude map) <br/> Default: <i>1.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.rast.arrow</i> is designed to help users better visualize surface water flow direction, as indicated in an aspect raster map layer. There are two ways to specify the aspect layer the program is to use. The first is to display the aspect map layer on the graphics monitor before running <i>d.rast.arrow</i>. The second method involves setting the <i>map</i> parameter to the name of the desired aspect map. This allows the arrows to be drawn over any other maps already displayed on the graphics monitor.</p>
<p><i>d.rast.arrow</i> will draw an arrow over each displayed cell to indicate in which direction the cell slopes. If the aspect layer has a category value denoting locations of &quot;unknown&quot; aspect, <i>d.rast.arrow</i> draws a question mark over the displayed cells of that category. Cells containing null data will be marked with an &quot;X&quot;. You can disable drawing of null data and unknown aspect values by setting its color to &quot;none&quot;.</p>
<p>When specifying the <i>magnitude_map</i> option, arrow lengths denoting magnitude will be extracted from the cell values of the specified map. In this case the tail of the arrow will be centered on the source cell. You may adjust the overall scale using the <i>scale</i> option. <i>d.rast.arrow</i> will ignore NULL and negative magnitudes, and will warn you if the debug level is set at 5 or higher. Be aware. If your application uses negative values for magnitude, you can use <i>r.mapcalc</i> to prepare the magnitude map to suit your needs (absolute value, inverted direction and so on).</p> <h2>NOTES</h2>
<p>By default, arrows are drawn at the size of a cell and cannot be seen if the raster map is relatively close in scale. You can use the <i>skip</i> option to draw arrows every n-th cell in both directions if you are working with relatively high resolutions. It may be useful to disable the grid in this case, which is accomplished by setting its color to &quot;none&quot;.</p>
<p>For GRASS and Compass type aspect maps, the cell values of the aspect map will determine the corresponding direction in 360 degrees. ANSWERS type aspect maps will be plotted in multiples of 15 degrees counterclockwise from east, and AGNPS and Drainage type aspect maps will be displayed in D8 representation, i.e. the eight multiples of 45 degrees. Cell values are 1 to 8 clockwise from north for AGNPS and 1 to 8 counterclockwise from north east for Drainage. See <i>r.watershed</i> for more details about the Drainage aspect. Terraflow (same as ArcGIS) type aspect map will use a power-of-two encoding clockwise from 1 for east to 128 for north east. See <i>r.terraflow</i> for more details about the Terraflow encoding.</p>
<p>GRASS aspect maps are measured using Cartesian conventions, i.e. in degrees counterclockwise from east. e.g.: <br/>
</p>
<pre>90  North
180 West
270 South
0,360 East
</pre><p>They can be created from a raster elevation map with <i>r.slope.aspect</i>.</p><p>Compass type aspect maps are measured in degrees clockwise from north.</p>
<p>This module uses oceanographic conventions, i.e. arrows point downslope or direction &quot;to&quot;, as opposed to atmospheric conventions (direction &quot;from&quot;).</p> <h2>EXAMPLE</h2>
<p>Convert U,V velocity component maps into magnitude,direction maps for use with <i>d.rast.arrow</i>: <br/>
</p>
<pre>r.mapcalc &quot;magnitude = sqrt(U_map^2 + V_map^2)&quot;
r.mapcalc &quot;direction = atan(U_map, V_map)&quot;
d.rast.arrow map=direction type=grass magnitude_map=magnitude skip=3 grid=none
</pre><p><i>Sea wind speed (magnitude) and direction shown in the Tasmanian Sea</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.frame,</i> <i>d.rast,</i> <i>d.rast.edit,</i> <i>d.rast.num,</i> <i>g.region,</i> <i>r.slope.aspect,</i> <i>r.watershed,</i> <i>r.terraflow</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original author <br/> Chris Rewerts <br/> <i>Agricultural Engineering,</i> <br/> Purdue University <br/> Magnitude and 360 arrow code <br/> Hamish Bowman <br/> <i>Department of Marine Science,</i> <br/> University of Otago, New Zealand <br/> Align grids with raster cells and Drainage aspect type <br/> Huidae Cho</p> <h2>SOURCE CODE</h2>
<p>Available at: d.rast.arrow source code (history)</p>
<p>Latest change: Thursday Feb 20 12:48:50 2025 in commit: 1633be4dc57dd1819a0f6ccd8ea4bc2b8bbec864</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
