---
title: "r.in.ascii(1)"
name: "r-in-ascii"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-ascii/"
description: "r.in.ascii – Converts a GRASS ASCII raster file to binary raster map."
---

<p><i></i><b>r.in.ascii</b> - Converts a GRASS ASCII raster file to binary raster map.</p> <h2>KEYWORDS</h2>
<p>raster, import, conversion, ASCII</p> <h2>SYNOPSIS</h2>
<p>r.in.ascii r.in.ascii --help r.in.ascii [-s] input=name output=name [type=string] [title=phrase] [multiplier=float] [null_value=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>SURFER (Golden Software) ASCII file will be imported</dd> 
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
<dd>Name of input file to be imported <br/> ’-’ for standard input</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of raster map to be created <br/> Default: CELL for integer values, DCELL for floating-point values <br/> Options: <i>CELL, FCELL, DCELL</i> <br/> <b>CELL</b>: Integer <br/> <b>FCELL</b>: Single precision floating point <br/> <b>DCELL</b>: Double precision floating point</dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Title for resultant raster map</dd> 
<dt><b>multiplier</b>=<i>float</i></dt> 
<dd>Multiplier for ASCII data <br/> Default: read from header</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value data cell <br/> Default: read from header</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.in.ascii</i> allows a user to create a (binary) GRASS raster map layer from an ASCII raster input file with (optional) TITLE.</p>
<p>The GRASS ASCII <b>input</b> file has a header section which describes the location and size of the data, followed by the data itself.</p>
<p>The header has 6 lines: <br/>
</p>
<pre>north:   xxxxxx.xx
south:   xxxxxx.xx
east:    xxxxxx.xx
west:    xxxxxx.xx
rows:    r
cols:    c
</pre><p>The north, south, east, and west field values entered are the coordinates of the edges of the geographic region. The rows and cols field values entered describe the dimensions of the matrix of data to follow. The data which follows is <i>r</i> rows of <i>c</i> integers.</p><p>Optionally the following parameters can be defined in the header section: <br/>
</p>
<pre>null: nn
type: float
multiplier: 2.
</pre>
<p>&quot;null&quot; defines a string or number to be converted to NULL value (no data). <br/> &quot;type&quot; defines the data type (int, float double) and is not required. <br/> &quot;multiplier&quot; is an optional parameter to multiply each cell value.</p> <h2>NOTES</h2>
<p>The geographic coordinates north, south, east, and west describe the outer edges of the geographic region. They run along the edges of the cells at the edge of the geographic region and <i>not</i> through the center of the cells at the edges. The NW value occurs at the beginning of the first line of data, and the SW value occurs at the beginning of the last line of data.</p>
<p>The data (which follows the header section) must contain r <i>x</i> c values, but it is not necessary that all the data for a row be on one line. A row may be split over many lines.</p>
<p>The imported cell type can be forced using the <b>type</b> option, default is auto-detection.</p>
<p>The header information in ESRI Raster ASCII files differs from GRASS. To convert an Arc/Info (ArcView) ASCII grid file into GRASS, see <i>r.in.gdal</i>.</p>
<p>SURFER (Golden Software) ASCII files may be imported by passing the <b>-s</b> flag.</p> <h2>EXAMPLE</h2>
<p>The following is a sample <b>input</b> file to <i>r.in.ascii</i>: <br/>
</p>
<pre>north:                   4299000.00
south:                   4247000.00
east:                     528000.00
west:                     500000.00
rows:                         10
cols:                         15
null:                      -9999
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.import,</i> <i>r.out.ascii,</i> <i>r.in.gdal,</i> <i>r.out.gdal,</i> <i>r.in.bin,</i> <i>r3.in.ascii</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Surfer support by Roger Miller</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.ascii source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
