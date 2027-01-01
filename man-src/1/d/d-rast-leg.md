---
title: "d.rast.leg(1)"
name: "d-rast-leg"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-rast-leg/"
description: "d.rast.leg – Displays a raster map and its legend on a graphics window"
---

<p><i></i><b>d.rast.leg</b> - Displays a raster map and its legend on a graphics window</p> <h2>KEYWORDS</h2>
<p>display, cartography, legend</p> <h2>SYNOPSIS</h2>
<p>d.rast.leg d.rast.leg --help d.rast.leg [-fns] map=name [lines=integer] [raster=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Flip legend</dd> 
<dt><b>-n</b></dt> 
<dd>Omit entries with missing label</dd> 
<dt><b>-s</b></dt> 
<dd>Draw smooth gradient</dd> 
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
<dd>Name of raster map to display</dd> 
<dt><b>lines</b>=<i>integer</i></dt> 
<dd>Number of lines to appear in the legend</dd> 
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Name of input raster map to generate legend from</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.rast.leg</i> shows a raster map along with its legend. It first clears the entire screen, then divides it into a main (left) and a minor (right) frames, and displays a raster map in the main frame and the map legend in the minor frame. The main frame remains active when the program finishes.</p> <h2>NOTES</h2>
<p>The legend may be flipped with the <b>-f</b> flag.</p>
<p>If the <b>lines</b> parameter is not given then the legend frame will display as many lines as number of categories in the map, otherwise, it will display the first <b>lines</b> minus 1 categories with the rest being truncated.</p>
<p>The user may adjust the <b>lines</b> parameter or the size of graphics window to get an appropriate result.</p>
<p>The user may specify a second raster map with the <b>raster</b> parameter from which the legend is generated. This is useful to visualize (time) series of raster maps with a common static legend instead of the default dynamic legend.</p>
<p>To remove all frames when clearing the display, use d.erase -f.</p> <h2>EXAMPLE</h2>
<p>In this example, the polar diagram of the ’aspect’ angle map in the North Carolina sample dataset is generated: <br/>
</p>
<pre>g.region raster=landclass96 -p
d.rast.leg landclass96
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.legend,</i> <i>d.erase,</i> <i>d.rast</i> <i></i></p> <h2>AUTHORS</h2>
<p>Jianping Xu, Scott Madry, Rutgers University <br/> Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: d.rast.leg source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
