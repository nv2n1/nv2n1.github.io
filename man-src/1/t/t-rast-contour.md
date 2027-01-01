---
title: "t.rast.contour(1)"
name: "t-rast-contour"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-contour/"
description: "t.rast.contour – Produces a space time vector dataset of specified contours from a space time raster dataset."
---

<p><i></i><b>t.rast.contour</b> - Produces a space time vector dataset of specified contours from a space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, contour, raster, vector, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.contour t.rast.contour --help t.rast.contour [-nt] input=name output=name [where=sql_query] basename=string [suffix=name] [step=float] [levels=float[,float,...]] [minlevel=float] [maxlevel=float] [cut=integer] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Register empty vector maps</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute tables</dd> 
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
<dt><b>basename</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>suffix</b>=<i>name</i></dt> 
<dd>Suffix to add at basename: set ’gran’ for granularity, ’time’ for the full time format, ’num’ for numerical suffix with a specific number of digits (default %%05) <br/> Default: <i>gran</i></dd> 
<dt><b>step</b>=<i>float</i></dt> 
<dd>Increment between contour levels</dd> 
<dt><b>levels</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>List of contour levels</dd> 
<dt><b>minlevel</b>=<i>float</i></dt> 
<dd>Minimum contour level</dd> 
<dt><b>maxlevel</b>=<i>float</i></dt> 
<dd>Maximum contour level</dd> 
<dt><b>cut</b>=<i>integer</i></dt> 
<dd>Minimum number of points for a contour line (0 -&gt; no limit) <br/> Default: <i>0</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r.contour processes to run in parallel, more than 1 process works only in conjunction with flag -t <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.contour</i> is designed to produce a space time vector dataset of specified contours from a space time raster dataset. This module works as a front-end to r.contour and therefore supports all parameter of this module. Hence, all raster map layers in a space time raster dataset are successively passed to r.contour that computes the contour lines. Please refer to the r.contour documentation for a detailed description. The new generated vector contour map layers will be registered in the output space time vector dataset, using the same time stamps as their raster map layer origins.</p>
<p>This module supports the parallel processing of r.contour module instances. The number of parallel processes can be set with the <i>nprocs</i> option. However, this will only work in conjunction with the <i>-t</i> flag, that avoids the creation of attribute tables. The parallel creation of attribute tables is not supported.</p>
<p>The <i>where</i> option allows selecting subsets of the input space time raster dataset.</p>
<p>The flag <i>-n</i> can be used to force the registration of empty vector map layers. Empty vector maps may occur in case that empty raster map layers should be converted into vector map layers, or in case the chosen steps or contour levels are not present in the raster map layers.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.contour,</i> <i>t.rast.db.select,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Geoinformatikbüro Dassau</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.contour source code (history)</p>
<p>Latest change: Tuesday Jan 27 12:40:13 2026 in commit: 5e8b13d47dd4fc81efa5abefe90c34f7a8291fb9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
