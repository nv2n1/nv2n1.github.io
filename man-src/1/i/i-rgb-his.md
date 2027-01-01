---
title: "i.rgb.his(1)"
name: "i-rgb-his"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-rgb-his/"
description: "i.rgb.his – Transforms raster maps from RGB (Red-Green-Blue) color space to HIS (Hue-Intensity-Saturation) color space."
---

<p><i></i><b>i.rgb.his</b> - Transforms raster maps from RGB (Red-Green-Blue) color space to HIS (Hue-Intensity-Saturation) color space.</p> <h2>KEYWORDS</h2>
<p>imagery, color transformation, RGB, HIS, IHS</p> <h2>SYNOPSIS</h2>
<p>i.rgb.his i.rgb.his --help i.rgb.his red=name green=name blue=name hue=name intensity=name saturation=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input raster map (red)</dd> 
<dt><b>green</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map (green)</dd> 
<dt><b>blue</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map (blue)</dd> 
<dt><b>hue</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map (hue)</dd> 
<dt><b>intensity</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map (intensity)</dd> 
<dt><b>saturation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map (saturation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.rgb.his</i> is an image processing program that processes three input raster map layers as red, green, and blue components and produces three output raster map layers representing the hue, intensity, and saturation of the data. The output raster map layers are created by a standard red-green-blue (RGB) to hue-intensity-saturation (HIS) color transformation. Each output raster map layer is given a linear gray scale color table. The current geographic region definition and mask settings are respected.</p> <h2>SEE ALSO</h2>
<p><i>i.his.rgb</i></p> <h2>AUTHOR</h2>
<p>David Satnik, GIS Laboratory, Central Washington University, <br/> with acknowledgements to Ali Vali, Space Research Center, for the core routine.</p> <h2>SOURCE CODE</h2>
<p>Available at: i.rgb.his source code (history)</p>
<p>Latest change: Saturday May 31 03:33:38 2025 in commit: 193579448e84c26e98f04e97918b6c61d5a2adff</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
