---
title: "i.his.rgb(1)"
name: "i-his-rgb"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-his-rgb/"
description: "i.his.rgb – Transforms raster maps from HIS (Hue-Intensity-Saturation) color space to RGB (Red-Green-Blue) color space."
---

<p><i></i><b>i.his.rgb</b> - Transforms raster maps from HIS (Hue-Intensity-Saturation) color space to RGB (Red-Green-Blue) color space.</p> <h2>KEYWORDS</h2>
<p>imagery, color transformation, RGB, HIS, IHS</p> <h2>SYNOPSIS</h2>
<p>i.his.rgb i.his.rgb --help i.his.rgb hue=name intensity=name saturation=name red=name green=name blue=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>hue</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map (hue)</dd> 
<dt><b>intensity</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map (intensity)</dd> 
<dt><b>saturation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map (saturation)</dd> 
<dt><b>red</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map (red)</dd> 
<dt><b>green</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map (green)</dd> 
<dt><b>blue</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map (blue)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.his.rgb</i> is an image processing program that processes three input raster map layers as hue, intensity and saturation components and produces three output raster map layers representing the red, green and blue components of this data. The output raster map layers are created by a standard hue-intensity-saturation (HIS) to red-green-blue (RGB) color transformation. Each output raster map layer is given a linear gray scale color table. The current geographic region and mask settings are respected.</p> <h2>NOTES</h2>
<p>It is not possible to process three bands with <i>i.his.rgb</i> and then exactly recover the original bands with <i>i.rgb.his</i>. This is due to loss of precision because of integer computations and rounding. Tests have shown that more than 70% of the original cell values will be reproduced exactly after transformation in both directions and that 99% will be within plus or minus 1. A few cell values may differ significantly from their original values.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.rgb.his,</i> <i>r.colors</i> <i></i></p> <h2>AUTHOR</h2>
<p>David Satnik, GIS Laboratory, Central Washington University</p>
<p>with acknowledgements to Ali Vali, Univ. of Texas Space Research Center, for the core routine.</p> <h2>SOURCE CODE</h2>
<p>Available at: i.his.rgb source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
