---
title: "i.image.mosaic(1)"
name: "i-image-mosaic"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-image-mosaic/"
description: "i.image.mosaic – Mosaics several images and extends colormap."
---

<p><i></i><b>i.image.mosaic</b> - Mosaics several images and extends colormap.</p> <h2>KEYWORDS</h2>
<p>imagery, geometry, mosaicking</p> <h2>SYNOPSIS</h2>
<p>i.image.mosaic i.image.mosaic --help i.image.mosaic input=name[,name,...] output=name [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.image.mosaic</i> mosaics several images or raster maps using the GRASS map calculator, and extends the colormap to the range of all images.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.patch,</i> <i>r.mapcalc</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Neteler, ITC-Irst, Trento, Italy Updated to GRASS 5.7 by Michael Barton, Arizona State University</p> <h2>SOURCE CODE</h2>
<p>Available at: i.image.mosaic source code (history)</p>
<p>Latest change: Thursday Nov 06 17:44:58 2025 in commit: 49643013d49fd2f0415476f39a02f0bc7db7c70b</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
