---
title: "r3.info(1)"
name: "r3-info"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-info/"
description: "r3.info – Outputs basic information about a user-specified 3D raster map layer."
---

<p><i></i><b>r3.info</b> - Outputs basic information about a user-specified 3D raster map layer.</p> <h2>KEYWORDS</h2>
<p>raster3d, metadata, voxel, extent</p> <h2>SYNOPSIS</h2>
<p>r3.info r3.info --help r3.info [-grh] map=name [format=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Print raster3d array information</dd> 
<dt><b>-r</b></dt> 
<dd>Print range</dd> 
<dt><b>-h</b></dt> 
<dd>Print raster3d history</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of 3D raster map</dd> 
<dt><b>format</b>=<i>name</i></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> <b>plain</b>: Plain text output <br/> <b>shell</b>: shell script style output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.info</i> reports metadata and range of 3D voxel maps.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.info</i> <i></i></p> <h2>AUTHORS</h2>
<p>Roman Waupotitsch, Michael Shapiro, Helena Mitasova, Bill Brown, Lubos Mitas, Jaro Hofierka</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.info source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
