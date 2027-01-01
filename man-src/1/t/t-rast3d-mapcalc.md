---
title: "t.rast3d.mapcalc(1)"
name: "t-rast3d-mapcalc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast3d-mapcalc/"
description: "t.rast3d.mapcalc – Performs r3.mapcalc expressions on maps of sampled space time 3D raster datasets."
---

<p><i></i><b>t.rast3d.mapcalc</b> - Performs r3.mapcalc expressions on maps of sampled space time 3D raster datasets.</p> <h2>KEYWORDS</h2>
<p>temporal, algebra, raster3d, voxel, time</p> <h2>SYNOPSIS</h2>
<p>t.rast3d.mapcalc t.rast3d.mapcalc --help t.rast3d.mapcalc [-ns] inputs=name[,name,...] expression=string [method=name[,name,...]] output=name basename=string [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Register Null maps</dd> 
<dt><b>-s</b></dt> 
<dd>Check the spatial topology of temporally related maps and process only spatially related maps</dd> 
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
<dt><b>inputs</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of the input space time raster3d datasets</dd> 
<dt><b>expression</b>=<i>string</i> <b>[required]</b></dt> 
<dd>r3.mapcalc expression applied to each time step of the sampled data</dd> 
<dt><b>method</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>The method to be used for sampling the input dataset <br/> Options: <i>start, during, overlap, contain, equal, follows, precedes</i> <br/> Default: <i>during,overlap,contain,equal</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time raster3d dataset</dd> 
<dt><b>basename</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r3.mapcalc processes to run in parallel <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast3d.mapcalc</i> provides exact the same functionality as <i>t.rast.mapcalc</i>, but for space time 3D raster datasets. Please refer to t.rast.mapcalc for documentation.</p>
<p>It is a simple wrapper for r3.mapcalc enhanced with temporal functions.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.mapcalc,</i> <i>t.rast3d.algebra,</i> <i>r3.mapcalc</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast3d.mapcalc source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
