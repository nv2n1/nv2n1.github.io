---
title: "r.composite(1)"
name: "r-composite"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-composite/"
description: "r.composite – Combines red, green and blue raster maps into a single composite raster map."
---

<p><i></i><b>r.composite</b> - Combines red, green and blue raster maps into a single composite raster map.</p> <h2>KEYWORDS</h2>
<p>raster, composite, RGB</p> <h2>SYNOPSIS</h2>
<p>r.composite r.composite --help r.composite [-dc] red=name green=name blue=name [levels=integer] [level_red=integer] [level_green=integer] [level_blue=integer] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Dither</dd> 
<dt><b>-c</b></dt> 
<dd>Use closest color</dd> 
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
<dt><b>red</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;red&gt;</dd> 
<dt><b>green</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;green&gt;</dd> 
<dt><b>blue</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;blue&gt;</dd> 
<dt><b>levels</b>=<i>integer</i></dt> 
<dd>Number of levels to be used for each component <br/> Options: <i>1-256</i> <br/> Default: <i>32</i></dd> 
<dt><b>level_red</b>=<i>integer</i></dt> 
<dd>Number of levels to be used for &lt;red&gt; <br/> Options: <i>1-256</i></dd> 
<dt><b>level_green</b>=<i>integer</i></dt> 
<dd>Number of levels to be used for &lt;green&gt; <br/> Options: <i>1-256</i></dd> 
<dt><b>level_blue</b>=<i>integer</i></dt> 
<dd>Number of levels to be used for &lt;blue&gt; <br/> Options: <i>1-256</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p>This program combines three raster maps to form a composite RGB map. For each input map layer, the corresponding component from the map’s color table is used (e.g. for the red map, the red component is used, and so on). In general, the maps should use a grey-scale color table.</p> <h2>NOTES</h2>
<p>The default number of intensity levels for each component is 32, resulting in a total of 32768 possible colors (equivalent to 15 bits per pixel). If significantly more levels than this are used, not only will <i>r.composite</i> take longer to run, but displaying the resulting layer with <i>d.rast</i> will also be significantly slower.</p>
<p>Floyd-Steinberg dithering is optionally used with the <b>-d</b> flag.</p> <h2>EXAMPLES</h2> <h3>RGB composite of three satellite bands</h3>
<p>Color composite of a LANDSAT scene (North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=lsat7_2002_10
r.composite blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30 \
            output=lsat7_2002_rgb
</pre> <h3>RGB composite with dithering</h3>
<p>Creating a composite RGB raster using 32 color levels per layer, with dithering: <br/>
</p>
<pre>r.composite -d red=elevation.r green=elevation.g blue=elevation.b \
            output=elev.composite
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.rast,</i> <i>d.rgb,</i> <i>r.blend,</i> <i>r.colors,</i> <i>r.rgb</i> <i></i></p>
<p><i></i> <i>Wikipedia Entry: Floyd-Steinberg dithering</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.composite source code (history)</p>
<p>Latest change: Tuesday Jun 03 10:48:19 2025 in commit: 9e409925132a46abf5f445dc9b9cd9308cf215b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
