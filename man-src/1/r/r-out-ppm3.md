---
title: "r.out.ppm3(1)"
name: "r-out-ppm3"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-ppm3/"
description: "r.out.ppm3 – Converts 3 GRASS raster layers (R,G,B) to a PPM image file."
---

<p><i></i><b>r.out.ppm3</b> - Converts 3 GRASS raster layers (R,G,B) to a PPM image file.</p> <h2>KEYWORDS</h2>
<p>raster, export, output</p> <h2>SYNOPSIS</h2>
<p>r.out.ppm3 r.out.ppm3 --help r.out.ppm3 [-c] red=string green=string blue=string output=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Add comments to describe the region</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>red</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;red&gt;</dd> 
<dt><b>green</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;green&gt;</dd> 
<dt><b>blue</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;blue&gt;</dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name for new PPM file. (use ’-’ for stdout)</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>r.out.ppm3</b> converts 3 GRASS raster layers (R,G,B) to a PPM image file, using the current region.</p>
<p>This program converts a GRASS raster map to a PPM image file using the current region settings.</p>
<p>To get the full area and resolution of the raster map, run: <br/>
</p>
<pre>g.region raster=[mapname]
</pre>
<p>before running <i>r.out.ppm3</i>.</p> <h2>NOTES</h2>
<p>One pixel is written for each cell value, so if ew_res and ns_res differ, the aspect ratio of the resulting image will be off.</p> <h2>SEE ALSO</h2>
<p><i>r.out.ppm,</i> <i>r.in.gdal,</i> <i>d.rgb</i></p> <h2>AUTHOR</h2>
<p>Glynn Clements <br/> Based upon <i>r.out.ppm</i> and <i>d.rgb</i>.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.ppm3 source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
