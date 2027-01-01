---
title: "t.rast.to.vect(1)"
name: "t-rast-to-vect"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-to-vect/"
description: "t.rast.to.vect – Converts a space time raster dataset into a space time vector dataset"
---

<p><i></i><b>t.rast.to.vect</b> - Converts a space time raster dataset into a space time vector dataset</p> <h2>KEYWORDS</h2>
<p>temporal, conversion, raster, vector, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.to.vect t.rast.to.vect --help t.rast.to.vect [-ntszbv] input=name output=name [where=sql_query] type=string basename=string [suffix=name] [column=string] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Register empty vector maps</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute tables</dd> 
<dt><b>-s</b></dt> 
<dd>Smooth corners of area features</dd> 
<dt><b>-z</b></dt> 
<dd>Write raster values as z coordinate <br/> Table is not created. Currently supported only for points.</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build vector topology <br/> Name must be SQL compliant</dd> 
<dt><b>-v</b></dt> 
<dd>Use raster values as categories instead of unique sequence (CELL only)</dd> 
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
<dd>Name of the input space time raster dataset</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time vector dataset</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>type</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Output feature type <br/> Options: <i>point, line, area</i></dd> 
<dt><b>basename</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>suffix</b>=<i>name</i></dt> 
<dd>Suffix to add at basename: set ’gran’ for granularity, ’time’ for the full time format, ’num’ for numerical suffix with a specific number of digits (default %%05) <br/> Default: <i>gran</i></dd> 
<dt><b>column</b>=<i>string</i></dt> 
<dd>Name of attribute column to store value <br/> Default: <i>value</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r.to.vect processes to run in parallel, more than 1 process works only in conjunction with flag -t <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.to.vect</i> is designed to convert a space time raster dataset into a space time vector dataset. This module works as a front-end to r.to.vect and therefore supports all parameter of this module. Hence, all raster map layers in a space time raster dataset are passed to r.to.vect that converts them into vector map layers (using point,line or area as conversion criteria). Please refer to the r.to.vect documentation for a detailed description of the raster to vector conversion options. The new generated vector map layers will be registered in the output space time vector dataset, using the same time stamps as their raster map layer origins.</p>
<p>This module supports the parallel processing of r.to.vect module instances. The number of parallel processes can be set with the <i>nprocs</i> option. However, this will only work in conjunction with the <i>-t</i> flag, that avoids the creation of attribute tables. The parallel creation of attribute tables is not supported.</p>
<p>The <i>where</i> option allows selecting subsets of the input space time raster dataset.</p>
<p>The flag <i>-n</i> can be used to force the registration of empty vector map layers. Empty vector maps may occur in case that empty raster map layers should be converted into vector map layers.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.to.vect,</i> <i>t.rast.db.select,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Geoinformatikbüro Dassau</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.to.vect source code (history)</p>
<p>Latest change: Tuesday Jan 27 12:40:13 2026 in commit: 5e8b13d47dd4fc81efa5abefe90c34f7a8291fb9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
