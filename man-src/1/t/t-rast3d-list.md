---
title: "t.rast3d.list(1)"
name: "t-rast3d-list"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast3d-list/"
description: "t.rast3d.list – Lists registered maps of a space time raster3d dataset."
---

<p><i></i><b>t.rast3d.list</b> - Lists registered maps of a space time raster3d dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, map management, list, raster3d, voxel, time</p> <h2>SYNOPSIS</h2>
<p>t.rast3d.list t.rast3d.list --help t.rast3d.list [-s] input=name [order=string[,string,...]] [columns=string[,string,...]] [where=sql_query] [method=string] [separator=character] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>order</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Order the space time dataset by category <br/> Options: <i>id, name, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, nsres, tbres, ewres, cols, rows, depths, number_of_cells, min, max</i> <br/> Default: <i>start_time</i></dd> 
<dt><b>columns</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Columns to be printed to stdout <br/> Options: <i>id, name, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, nsres, tbres, ewres, cols, rows, depths, number_of_cells, min, max</i> <br/> Default: <i>name,mapset,start_time,end_time</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Method used for data listing <br/> Options: <i>cols, comma, delta, deltagaps, gran</i> <br/> Default: <i>cols</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator character between the output columns <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast3d.list</i> provides the same functionality as t.rast.list, the only difference is the 3D raster map layer metadata. Please refer to the manual page of t.rast.list.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.list,</i> <i>g.list,</i> <i>t.create,</i> <i>t.info,</i> <i>t.list,</i> <i>t.vect.list</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast3d.list source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
