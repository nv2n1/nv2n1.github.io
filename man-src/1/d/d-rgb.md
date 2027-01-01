---
title: "d.rgb(1)"
name: "d-rgb"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-rgb/"
description: "d.rgb – Displays three user-specified raster maps as red, green, and blue overlays in the active graphics frame."
---

<p><i></i><b>d.rgb</b> - Displays three user-specified raster maps as red, green, and blue overlays in the active graphics frame.</p> <h2>KEYWORDS</h2>
<p>display, graphics, raster, RGB</p> <h2>SYNOPSIS</h2>
<p>d.rgb d.rgb --help d.rgb [-n] red=name green=name blue=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Make null cells opaque</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>red</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;red&gt;</dd> 
<dt><b>green</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;green&gt;</dd> 
<dt><b>blue</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;blue&gt;</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.rgb</i> displays three user-specified raster maps as red, green, and blue overlays in the active graphics frame.</p>
<p><i>RGB</i> stands for <b>red</b>, <b>green</b>, and <b>blue</b>. <i>d.rgb</i> visually combines three raster maps to form a color image. For each map, the corresponding component from the layer’s color table is used (e.g. for the red layer, the red component is used, and so on). In general, the input raster maps should use a grey-scale color table.</p> <h2>NOTES</h2>
<p><i>d.rgb</i> does not attempt to quantize the combined image into a fixed number of colors. Nor does it have an option to generate a composite layer (see <i>r.composite</i> for that). The image and raster maps will not display properly if the graphics device does not have a reasonable sampling of the RGB color-space.</p>
<p>If color quality of satellite image color composites seems to appear poor, run <i>i.colors.enhance</i> on the selected satellite channels.</p>
<p>An alternative is the assignment of grey color tables to each band with <i>r.colors</i>: <br/>
</p>
<pre>r.info -r image.1
min=0
max=255
r.colors map=image.1 color=grey
r.colors map=image.2 rast=image.1
r.colors map=image.3 rast=image.1
</pre>
<p>To write out the color composite to a combined R/G/B raster maps, use <i>r.composite</i>.</p> <h2>EXAMPLE</h2>
<p>Visual color composite of a LANDSAT scene (North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=lsat7_2002_10 -p
d.rgb blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30
</pre><p><i>Figure: Visual color composite of a LANDSAT scene (North Carolina sample dataset)</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.colortable,</i> <i>d.his,</i> <i>r.blend,</i> <i>r.mapcalc,</i> <i>r.colors,</i> <i>r.composite</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: d.rgb source code (history)</p>
<p>Latest change: Thursday May 08 14:17:52 2025 in commit: 3caa352f78f86a51ca463a6f1ba7ffe3db9771df</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
