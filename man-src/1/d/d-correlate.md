---
title: "d.correlate(1)"
name: "d-correlate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-correlate/"
description: "d.correlate – Prints a graph of the correlation between raster maps (in pairs)."
---

<p><i></i><b>d.correlate</b> - Prints a graph of the correlation between raster maps (in pairs).</p> <h2>KEYWORDS</h2>
<p>display, statistics, raster, diagram, correlation</p> <h2>SYNOPSIS</h2>
<p>d.correlate d.correlate --help d.correlate map=name[,name,...] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of raster map(s)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.correlate</i> displays graphically the results of a <i>r.stats</i> analysis run on two raster map layers. This module highlights the correlation (or lack of it) among data layers (scattergram).</p>
<p>The results are displayed in the active display frame on the user’s graphics monitor. <i>d.correlate</i> erases the active frame before displaying results. If no graphics monitor is open, a file map.png is generated in the current directory.</p> <h2>NOTES</h2>
<p>If three or four map layers are specified, the correlation among each combination of two data layers is displayed.</p> <h2>EXAMPLE</h2>
<p>Scatterplot of two LANDSAT TM7 channels (North Carolina sample dataset):</p>

<pre>g.region raster=lsat7_2002_30 -p
d.correlate map=lsat7_2002_30,lsat7_2002_40
</pre><p><br/>
Scatterplot of two LANDSAT TM7 channels</p><h2>SEE ALSO</h2>
<p><i></i> <i>d.text,</i> <i>d.graph,</i> <i>r.coin,</i> <i>r.regression.line,</i> <i>r.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p>
<p>Rewritten to GRASS 6 (from csh to sh) by Markus Neteler; from sh to Python by Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: d.correlate source code (history)</p>
<p>Latest change: Wednesday Feb 12 23:02:46 2025 in commit: 9c1146064f7c3c21fb0746063fa8bd2cdf4633cb</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
