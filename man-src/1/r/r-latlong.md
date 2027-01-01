---
title: "r.latlong(1)"
name: "r-latlong"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-latlong/"
description: "r.latlong – Creates a latitude/longitude raster map."
---

<p><i></i><b>r.latlong</b> - Creates a latitude/longitude raster map.</p> <h2>KEYWORDS</h2>
<p>raster, latitude, longitude, projection</p> <h2>SYNOPSIS</h2>
<p>r.latlong r.latlong --help r.latlong [-l] input=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>Longitude output</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output latitude or longitude raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.latlong</i> creates a latitude (degree decimal) map, or longitude if the -l flag is used, from any map in any projection using PROJ library. This is an input to <i>r.sun</i> and <i>i.evapo.potrad</i>.</p> <h2>NOTES</h2>
<p>The PROJ website.</p> <h2>TODO</h2>
<p>Datum transform is not implemented, the same datum is taken as output.</p> <h2>EXAMPLE</h2>
<pre>g.region raster=elevation -p
r.latlong input=elevation output=latitude
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.sun,</i> <i>r.sunhours</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, International Rice Research Institute, The Philippines</p> <h2>SOURCE CODE</h2>
<p>Available at: r.latlong source code (history)</p>
<p>Latest change: Saturday Nov 15 06:40:22 2025 in commit: e9e31a04af129ae3fcac227885cbbd77ce70d803</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
