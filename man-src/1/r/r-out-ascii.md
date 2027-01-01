---
title: "r.out.ascii(1)"
name: "r-out-ascii"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-ascii/"
description: "r.out.ascii – Converts a raster map layer into a GRASS ASCII text file."
---

<p><i></i><b>r.out.ascii</b> - Converts a raster map layer into a GRASS ASCII text file.</p> <h2>KEYWORDS</h2>
<p>raster, export, output, ASCII, Surfer, Modflow, Lisflood</p> <h2>SYNOPSIS</h2>
<p>r.out.ascii r.out.ascii --help r.out.ascii [-hsmli] input=name [output=name] [precision=integer] [width=integer] [null_value=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-h</b></dt> 
<dd>Suppress printing of header information</dd> 
<dt><b>-s</b></dt> 
<dd>Write SURFER (Golden Software) ASCII grid</dd> 
<dt><b>-m</b></dt> 
<dd>Write MODFLOW (USGS) ASCII array</dd> 
<dt><b>-l</b></dt> 
<dd>Write LISFLOOD (EU) ASCII array</dd> 
<dt><b>-i</b></dt> 
<dd>Force output of integer values</dd> 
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
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output ASCII grid map (use out=- for stdout)</dd> 
<dt><b>precision</b>=<i>integer</i></dt> 
<dd>Number of significant digits (floating point only)</dd> 
<dt><b>width</b>=<i>integer</i></dt> 
<dd>Number of values printed before wrapping a line (only SURFER or MODFLOW format)</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String to represent null cell (GRASS grid only) <br/> Default: <i>*</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.out.ascii</i> converts a user-specified raster map layer (<b>input=</b><i>name</i>) into an ASCII grid in a text file (<b>output=</b><i>name</i>) suitable for export to other computer systems.</p>
<p>The GRASS program <i>r.in.ascii</i> can be used to perform the reverse function, converting an ASCII file in suitable format to GRASS raster map format.</p>
<p>To write a SURFER .grd ASCII GRID file (with reverted row order and different header) use the <i>-s</i> flag: <br/>
</p>
<pre>r.out.ascii -s input=inname output=outname.grd [dp=value]
</pre><p>NULL data are coded to &quot;1.70141e+038&quot; for SURFER ASCII GRID files (ignoring the <i>null=</i> parameter).</p><p>To write a LISFLOOD .dem ASCII GRID file (with different header) use the <i>-l</i> flag: <br/>
</p>
<pre>r.out.ascii -l input=inname output=outname.dem
</pre><p>NULL data output are set by the user at &quot;-9999&quot; in this case, see below:
</p><pre>ncols		1514
nrows		2747
xllcorner	212236
yllcorner	2910116
cellsize	120
NODATA_value	-9999
</pre> <h2>NOTES</h2>
<p>The output from <i>r.out.ascii</i> may be placed into a file by using the UNIX redirection mechanism; e.g.: <br/>
</p>
<pre>r.out.ascii input=soils output=- &gt; out.file
</pre>
<p>The output file out.file can then be printed or copied onto a CDROM or floppy disk for export purposes.</p>
<p>To export the raster values as x,y,z values of cell centers (one per line) use the <i>r.out.xyz</i> module.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.in.ascii,</i> <i>r.in.gdal,</i> <i>r.out.bin,</i> <i>r.out.gdal,</i> <i>r.out.xyz</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p>
<p>Surfer support by Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.ascii source code (history)</p>
<p>Latest change: Sunday Oct 05 01:26:10 2025 in commit: 14fd3ee61b78346fc901c0aa1d874c83c16cc51a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
