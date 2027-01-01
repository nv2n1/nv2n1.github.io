---
title: "r.rgb(1)"
name: "r-rgb"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-rgb/"
description: "r.rgb – Splits a raster map into red, green and blue maps."
---

<p><i></i><b>r.rgb</b> - Splits a raster map into red, green and blue maps.</p> <h2>KEYWORDS</h2>
<p>raster, RGB, separate, split</p> <h2>SYNOPSIS</h2>
<p>r.rgb r.rgb --help r.rgb input=name [red=name] [green=name] [blue=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>red</b>=<i>name</i></dt> 
<dd>Red channel raster map name</dd> 
<dt><b>green</b>=<i>name</i></dt> 
<dd>Green channel raster map name</dd> 
<dt><b>blue</b>=<i>name</i></dt> 
<dd>Blue channel raster map name</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.rgb</i> generates separate red, green and blue maps from a raster map and its associated color table (grey255).</p> <h2>EXAMPLE</h2>
<pre>g.region raster=elevation -p
r.rgb input=elevation red=elevation.r green=elevation.g blue=elevation.b
</pre>
<p>In this case <i>r.rgb</i> produces in the current mapset three new raster maps - ’elevation.r’, ’elevation.g’, ’elevation.b’.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.composite,</i> <i>r.blend,</i> <i>r.colors,</i> <i>r.mapcalc</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.rgb source code (history)</p>
<p>Latest change: Thursday Feb 20 12:48:50 2025 in commit: 1633be4dc57dd1819a0f6ccd8ea4bc2b8bbec864</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
