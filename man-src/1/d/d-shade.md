---
title: "d.shade(1)"
name: "d-shade"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-shade/"
description: "d.shade – Drapes a color raster over an shaded relief or aspect map."
---

<p><i></i><b>d.shade</b> - Drapes a color raster over an shaded relief or aspect map.</p> <h2>KEYWORDS</h2>
<p>display, elevation, relief, hillshade, visualization</p> <h2>SYNOPSIS</h2>
<p>d.shade d.shade --help d.shade [-n] shade=name color=name [brighten=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Respect NULL values while drawing</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>shade</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of shaded relief or aspect raster map</dd> 
<dt><b>color</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster to drape over relief raster map <br/> Typically, this raster is elevation or other colorful raster</dd> 
<dt><b>brighten</b>=<i>integer</i></dt> 
<dd>Percent to brighten <br/> Options: <i>-99-99</i> <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.shade</i> will drape a color raster map over a shaded relief map. In place of shaded relief, any raster map can be used including aspect or slope. The color raster map is usually an elevation raster map with colorful color table (as opposed to gray scale color table). However, any raster map can be used including categorical raster maps.</p>
<p>The advantage of this module is that it allows visualizing the shaded map without a need to create a new raster which would combine both. Comparing to creating shaded relief as semi-transparent overlay on the color raster map, this module gives result with more saturated colors.</p>
<p>The input for this module can be created for example using r.slope.aspect or r.relief <br/> .</p> <h2>NOTES</h2>
<p>Refer to the <i>d.his</i> help page for more details; <i>d.shade</i> is simply a frontend to that module.</p> <h2>EXAMPLES</h2>
<p>In this example, the aspect map in the North Carolina sample dataset is used to hillshade the elevation map: <br/>
</p>
<pre>g.region raster=aspect -p
d.mon wx0
d.shade shade=aspect color=elevation
</pre>
<p>Figure: A detail of raster created by applying shading effect of aspect to elevation raster map from North Carolina dataset elevation map In this next example, a shaded relief raster map is created and used to create a colorized hillshade: <br/>
</p>
<pre>g.region raster=elevation
r.relief input=elevation output=elevation_shaded_relief
d.mon wx1
d.shade shade=elevation_shaded_relief color=elevation
</pre>
<p>Interesting visualizations can be created using different color tables for elevation raster map, for example using haxby color table.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.his,</i> <i>g.pnmcomp,</i> <i>r.shade,</i> <i>r.slope.aspect,</i> <i>r.relief</i> <br/> wxGUI 3D viewer (NVIZ) </p> <h2>AUTHORS</h2>
<p>Unknown; updated to GRASS 5.7 by Michael Barton</p> <h2>SOURCE CODE</h2>
<p>Available at: d.shade source code (history)</p>
<p>Latest change: Monday Dec 15 16:57:16 2025 in commit: dd421a0dcdc853499c1b261152520e058b20f1ea</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
