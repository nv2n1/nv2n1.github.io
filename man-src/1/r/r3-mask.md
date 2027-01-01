---
title: "r3.mask(1)"
name: "r3-mask"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-mask/"
description: "r3.mask – Establishes the current working 3D raster mask."
---

<p><i></i><b>r3.mask</b> - Establishes the current working 3D raster mask.</p> <h2>KEYWORDS</h2>
<p>raster3d, mask, null data, no-data, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.mask r3.mask --help r3.mask map=string [maskvalues=val[-val][,val[-val],...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>3D raster map with reference values</dd> 
<dt><b>maskvalues</b>=<i>val[-val][,</i><i>val[-val]</i>,...]</dt> 
<dd>List of cell values to be masked out</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.mask</i> facilitates the creation of a raster3d &quot;MASK&quot; map to control raster3d operations. The raster3d <i>map</i> is used as the reference map. Cells in the mask are marked as &quot;mask out&quot; if the corresponding cell in <i>map</i> contains a value in the range specified with <i>maskvalues</i>.</p> <h2>NOTES</h2>
<p>Before a new 3D-mask can be created the existing mask has to be removed with <i>g.remove</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.remove</i> <i></i></p> <h2>AUTHORS</h2>
<p>Roman Waupotitsch, Michael Shapiro, Helena Mitasova, Bill Brown, Lubos Mitas, Jaro Hofierka</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.mask source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
