---
title: "r3.null(1)"
name: "r3-null"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-null/"
description: "r3.null – Explicitly create the 3D NULL-value bitmap file."
---

<p><i></i><b>r3.null</b> - Explicitly create the 3D NULL-value bitmap file.</p> <h2>KEYWORDS</h2>
<p>raster3d, map management, null data, no-data, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.null r3.null --help r3.null map=string [setnull=val[-val][,val[-val],...]] [null=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>string</i> <b>[required]</b></dt> 
<dd>3D raster map for which to modify null values</dd> 
<dt><b>setnull</b>=<i>val[-val][,</i><i>val[-val]</i>,...]</dt> 
<dd>List of cell values to be set to NULL</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>The value to replace the null value by</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.null</i> modifies the NULL values of a 3D raster map.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.null</i> <i></i></p> <h2>AUTHORS</h2>
<p>Roman Waupotitsch, Michael Shapiro, Helena Mitasova, Bill Brown, Lubos Mitas, Jaro Hofierka</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.null source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
