---
title: "d.grid(1)"
name: "d-grid"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-grid/"
description: "d.grid – Overlays a user-specified grid in the active display frame on the graphics monitor."
---

<p><i></i><b>d.grid</b> - Overlays a user-specified grid in the active display frame on the graphics monitor.</p> <h2>KEYWORDS</h2>
<p>display, cartography, graticule, grid</p> <h2>SYNOPSIS</h2>
<p>d.grid d.grid --help d.grid [-agwcdfnbt] size=value [origin=east,north] [direction=string] [width=float] [color=name] [border_color=name] [text_color=name] [bgcolor=name] [fontsize=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Align the origin to the east-north corner of the current region</dd> 
<dt><b>-g</b></dt> 
<dd>Draw geographic grid (referenced to current ellipsoid)</dd> 
<dt><b>-w</b></dt> 
<dd>Draw geographic grid (referenced to WGS84 ellipsoid)</dd> 
<dt><b>-c</b></dt> 
<dd>Draw ’+’ marks instead of grid lines</dd> 
<dt><b>-d</b></dt> 
<dd>Draw ’.’ marks instead of grid lines</dd> 
<dt><b>-f</b></dt> 
<dd>Draw fiducial marks instead of grid lines</dd> 
<dt><b>-n</b></dt> 
<dd>Disable grid drawing</dd> 
<dt><b>-b</b></dt> 
<dd>Disable border drawing</dd> 
<dt><b>-t</b></dt> 
<dd>Disable text drawing</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>size</b>=<i>value</i> <b>[required]</b></dt> 
<dd>Size of grid to be drawn (in map units) <br/> 0 for north-south resolution of the current region. In map units or DDD:MM:SS format. Example: &quot;1000&quot; or &quot;0:10&quot;</dd> 
<dt><b>origin</b>=<i>east,north</i></dt> 
<dd>Lines of the grid pass through this coordinate <br/> Default: <i>0,0</i></dd> 
<dt><b>direction</b>=<i>string</i></dt> 
<dd>Draw only east-west lines, north-south lines, or both <br/> Options: <i>both, east-west, north-south</i> <br/> Default: <i>both</i></dd> 
<dt><b>width</b>=<i>float</i></dt> 
<dd>Grid line width</dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Grid color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>gray</i></dd> 
<dt><b>border_color</b>=<i>name</i></dt> 
<dd>Border color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>text_color</b>=<i>name</i></dt> 
<dd>Text color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>gray</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>fontsize</b>=<i>integer</i></dt> 
<dd>Font size for gridline coordinate labels <br/> Options: <i>1-72</i> <br/> Default: <i>9</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.grid</i> overlays a grid of user-defined size and color in the active display frame on the graphics monitor. The grid can be created as a standard rectangular grid or a geographic grid.</p>
<p>If the user provides a <b>-g</b> flag a geographic (projected) grid will be drawn. With the <b>-g</b> flag the <b>size</b> argument accepts both decimal degrees and colon separated ddd:mm:ss coordinates (eg. 00:30:00 for half of a degree). A geographic grid cannot be drawn for a <i>latitude/longitude</i> or <i>XY</i> projection.</p>
<p>Colors may be standard named GRASS colors (red, green, aqua, etc.) or a numerical R:G:B triplet, where component values range from 0-255. Grid color can be set with option <b>color</b>. Options <b>text_color</b> and <b>bgcolor</b> set the color of the text and its background.</p>
<p>The grid drawing may be turned off by using the <b>-n</b> flag. <br/> The border drawing may be turned off by using the <b>-b</b> flag. <br/> The coordinate text may be turned off by using the <b>-t</b> flag. <br/>
</p>
<p>To draw grid lines at different intervals, e.g. at high latitudes, you can run the module twice, once with <b>direction</b>=<i>east-west</i> at one interval <b>size</b>, and again with <b>direction</b>=<i>north-south</i> at another interval <b>size</b>.</p> <h2>EXAMPLES</h2>
<p>To draw a red geographic grid with 30 minute grid spacing, run one of the following commands: <br/>
</p>
<pre>d.grid -g size=00:30:00 color=red
</pre>
<p>or <br/>
</p>
<pre>d.grid -g size=0.5 color=255:0:0
</pre><p><i>Figure: Showing a geographic grid in red line color</i> To draw a blue standard rectangular grid at a 500 (meter) spacing run the following: <br/>
</p>
<pre>d.grid size=500 color=blue
</pre><p><i>Figure: Showing a rectangular grid in blue line color</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.barscale,</i> <i>d.legend,</i> <i>d.geodesic,</i> <i>d.rhumbline,</i> <i>d.erase,</i> <i>d.frame,</i> <i>d.rast,</i> <i>v.mkgrid</i> <i></i></p> <h2>AUTHORS</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory <br/> Geogrid support: Bob Covill <br/> Border support: Markus Neteler <br/> Text and RGB support: Hamish Bowman <br/> Background color implemented as part of GSoC 2016 by Adam Laza, CTU in Prague</p> <h2>SOURCE CODE</h2>
<p>Available at: d.grid source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
