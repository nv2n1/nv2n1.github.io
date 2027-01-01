---
title: "r.in.poly(1)"
name: "r-in-poly"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-poly/"
description: "r.in.poly – Creates raster maps from ASCII polygon/line/point data files."
---

<p><i></i><b>r.in.poly</b> - Creates raster maps from ASCII polygon/line/point data files.</p> <h2>KEYWORDS</h2>
<p>raster, import</p> <h2>SYNOPSIS</h2>
<p>r.in.poly r.in.poly --help r.in.poly input=name output=name [title=phrase] [type=string] [null=integer] [rows=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input file; or &quot;-&quot; to read from stdin</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Title for resultant raster map</dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of raster map to be created <br/> Storage type for resultant raster map <br/> Options: <i>CELL, FCELL, DCELL</i> <br/> Default: <i>CELL</i> <br/> <b>CELL</b>: Integer <br/> <b>FCELL</b>: Single precision floating point <br/> <b>DCELL</b>: Double precision floating point</dd> 
<dt><b>null</b>=<i>integer</i></dt> 
<dd>Integer representing NULL value data cell</dd> 
<dt><b>rows</b>=<i>integer</i></dt> 
<dd>Number of rows to hold in memory <br/> Default: <i>4096</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.in.poly</i> allows the creation of GRASS binary raster maps from ASCII files in the current directory containing polygon, linear, and point features.</p>
<p>The <b>input</b> file is an ASCII text file containing the polygon, linear, and point feature definitions. The format of this file is described in the <i>INPUT FORMAT</i> section below.</p>
<p>The number of raster <b>rows</b> to hold in memory is per default 4096. This parameter allows users with less memory (or more) on their system to control how much memory <i>r.in.poly</i> uses. Usually the default value is fine.</p> <h2>NOTES</h2>
<p>The data will be imported using the current region settings to set the new raster map’s bounds and resolution. Any features falling outside the current region will be cropped. The region settings are controlled with the <i>g.region</i> module.</p>
<p>The format is a simplified version of the standard GRASS vector ASCII format used by <i>v.in.ascii</i>.</p>
<p>Polygons are filled, i.e. they define an area.</p> <h3>Input Format</h3>
<p>The input format for the <b>input</b> file consists of sections describing either polygonal areas, linear features, or point features. The basic format is: <br/>
</p>
<pre>A                      &lt;for polygonal areas&gt;
    easting northing
    .
    .
    .
=   cat# label
L                      &lt;for linear features&gt;
    easting northing
    .
    .
    .
=   cat# label
P                      &lt;for single cell point features&gt;
    easting northing
=   cat# label
</pre>
<p>The A signals the beginning of a filled polygon. It must appear in the first column. The L signals the beginning of a linear feature. It also must appear in the first column. The P signals the beginning of a single cell point feature. Again, it must appear in the first column. The coordinates of the vertices of the polygon, or the coordinates defining the linear or point feature follow and must have a space in the first column and at least one space between the <i>easting</i> and the <i>northing.</i> To give meaning to the features, the &quot;=&quot; indicates that the feature currently being processed has category value <i>cat#</i> (which must be an integer) and a <i>label</i> (which may be more than one word, or which may be omitted).</p> <h2>EXAMPLE</h2>
<p>An area described by four points: <br/>
</p>
<pre>A
  591316.80   4926455.50
  591410.25   4926482.40
  591434.60   4926393.60
  591341.20   4926368.70
= 42 stadium
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.colors,</i> <i>d.rast.edit,</i> <i>g.region,</i> <i>r.in.xyz,</i> <i>r.patch,</i> <i>v.in.ascii,</i> <i>wxGUI vector digitizer</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.poly source code (history)</p>
<p>Latest change: Friday Mar 07 07:39:48 2025 in commit: e1e37d87e78212dfcf4c97aaf32c54042adbd2b0</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
