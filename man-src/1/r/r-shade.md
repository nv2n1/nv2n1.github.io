---
title: "r.shade(1)"
name: "r-shade"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-shade/"
description: "r.shade – Drapes a color raster over an shaded relief or aspect map."
---

<p><i></i><b>r.shade</b> - Drapes a color raster over an shaded relief or aspect map.</p> <h2>KEYWORDS</h2>
<p>raster, elevation, relief, hillshade, visualization</p> <h2>SYNOPSIS</h2>
<p>r.shade r.shade --help r.shade [-c] shade=name color=name output=name [brighten=integer] [bgcolor=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Use colors from color tables for NULL values</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of shaded raster map</dd> 
<dt><b>brighten</b>=<i>integer</i></dt> 
<dd>Percent to brighten <br/> Options: <i>-99-99</i> <br/> Default: <i>0</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Color to use instead of NULL values <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot;</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.shade</i> will drape a color raster map over a shaded relief map. In place of shaded relief, any raster map can be used including aspect or slope. The color raster map is usually an elevation raster map with colorful color table (as opposed to gray scale color table). However, any raster map can be used including categorical raster maps. The result is a raster map created from elevation and the shade raster.</p>
<p>Comparing to creating shaded relief as semi-transparent overlay on the color raster map, this module gives result with more saturated colors.</p>
<p>The input for this module can be created for example using <i>r.slope.aspect</i> or <i>r.relief</i>.</p>
<p>NULL values are propagated by default, so if any of the two input rasters contains NULL cell NULL will be also in the output. If <b>-c</b> flag is used and cell in <b>color</b> raster is NULL, just <b>shade</b> color is used. If cell in <b>shade</b> raster is NULL, shading effect is not applied and original colors are used. If <b>bgcolor</b> option is used, NULL value in any input raster will be in the output replaced by the given color.</p> <h2>NOTES</h2>
<p>Refer to the <i>r.his</i> help page for more details; <i>r.shade</i> is a frontend to that module with addition of brightness support similar to one provided by <i>d.shade</i>. However, note that the brightness is not implemenented in the same way as for <i>d.shade</i> and the results might be different. <i>r.shade</i> is using method described in <i>r.his</i> manual page.</p> <h2>EXAMPLES</h2>
<p>In this example, the aspect map in the North Carolina sample dataset is used to hillshade the elevation map: <br/>
</p>
<pre>g.region raster=aspect -p
r.shade shade=aspect color=elevation output=elevation_aspect_shaded
d.mon wx0
d.rast elevation_aspect_shaded
</pre>
<p>In this next example, a shaded relief raster map is created and used to create a colorized hillshade raster map for later use: <br/>
</p>
<pre>g.region raster=elevation
r.relief input=elevation output=elevation_shaded_relief
r.shade shade=elevation_shaded_relief color=elevation \
    output=elevation_relief_shaded
d.mon wx1
d.rast elevation_relief_shaded
</pre>
<p>Interesting visualizations can be created using different color tables for elevation raster map, for example using haxby color table.</p>
<p>Figure: A detail of raster created by applying shading effect of shaded relief (hillshade) to elevation raster map from North Carolina dataset elevation map</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.his,</i> <i>d.his,</i> <i>d.shade,</i> <i>g.pnmcomp,</i> <i>r.slope.aspect,</i> <i>r.relief</i> <i></i></p> <h2>AUTHORS</h2>
<p>Hamish Bowman <br/> Vaclav Petras, NCSU GeoForAll Lab <br/> Inspired by <i>d.shade</i> and manual for <i>r.his</i>.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.shade source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
