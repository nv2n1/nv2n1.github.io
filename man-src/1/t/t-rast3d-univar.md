---
title: "t.rast3d.univar(1)"
name: "t-rast3d-univar"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast3d-univar/"
description: "t.rast3d.univar – Calculates univariate statistics from the non-null cells for each registered 3D raster map of a space time 3D raster dataset."
---

<p><i></i><b>t.rast3d.univar</b> - Calculates univariate statistics from the non-null cells for each registered 3D raster map of a space time 3D raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, statistics, raster3d, voxel, time, parallel</p> <h2>SYNOPSIS</h2>
<p>t.rast3d.univar t.rast3d.univar --help t.rast3d.univar [-es] input=name [zones=name] [nprocs=integer] [output=name] [where=sql_query] [separator=character] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Calculate extended statistics</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress printing of column names</dd> 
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
<dd>Name of the input space time raster3d dataset</dd> 
<dt><b>zones</b>=<i>name</i></dt> 
<dd>Raster map with zones to compute statistics for <br/> Raster map with zones to compute statistics for (needs to be CELL)</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator character between the output columns <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast3d.univar</i> provides the same functionality as t.rast.univar, the only difference is the 3D raster map layer metadata. Please refer to the manual page of t.rast.univar for documentation and examples.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.univar,</i> <i>t.create,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture <br/> Stefan Blumentrath (support for zones)</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast3d.univar source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
