---
title: "t.rast3d.algebra(1)"
name: "t-rast3d-algebra"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast3d-algebra/"
description: "t.rast3d.algebra – Apply temporal and spatial operations on space time 3D raster datasets using temporal 3D raster algebra."
---

<p><i></i><b>t.rast3d.algebra</b> - Apply temporal and spatial operations on space time 3D raster datasets using temporal 3D raster algebra.</p> <h2>KEYWORDS</h2>
<p>temporal, algebra, raster3d, voxel, time</p> <h2>SYNOPSIS</h2>
<p>t.rast3d.algebra t.rast3d.algebra --help t.rast3d.algebra [-sng] expression=string basename=string [nprocs=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Check the spatial topology of temporally related maps and process only spatially related maps</dd> 
<dt><b>-n</b></dt> 
<dd>Register Null maps</dd> 
<dt><b>-g</b></dt> 
<dd>Use granularity sampling instead of the temporal topology approach</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>expression</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Algebraic expression for temporal and spatial analysis of space time 3D raster datasets</dd> 
<dt><b>basename</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r3.mapcalc processes to run in parallel <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast3d.algebra</i> performs temporal and spatial map algebra operations on space time 3D raster datasets (STR3DS) by using the temporal 3D raster algebra.</p> <h3>NOTES</h3>
<p>The module expects an <b>expression</b> as input parameter in the following form:</p>
<p>&quot;result = expression&quot;</p>
<p>The statement structure is exact the same as of <i>t.rast.algebra</i>, see t.rast.algebra but allows four-dimensional indexing.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.algebra,</i> <i>t.rast3d.mapcalc,</i> <i>r.mapcalc,</i> <i>t.vect.algebra,</i> <i>t.select</i> <i></i></p> <h2>AUTHORS</h2>
<p>Thomas Leppelt, Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast3d.algebra source code (history)</p>
<p>Latest change: Monday Nov 03 07:06:22 2025 in commit: 072a1ce62e0d4ac0444c685586c2d9bc210226b4</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
