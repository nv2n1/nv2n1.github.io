---
title: "r3.in.bin(1)"
name: "r3-in-bin"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-in-bin/"
description: "r3.in.bin – Imports a binary raster file into a GRASS 3D raster map."
---

<p><i></i><b>r3.in.bin</b> - Imports a binary raster file into a GRASS 3D raster map.</p> <h2>KEYWORDS</h2>
<p>raster3d, import, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.in.bin r3.in.bin --help r3.in.bin [-rdis] input=name output=name bytes=integer [order=string] north=float south=float east=float west=float bottom=float top=float rows=integer cols=integer depths=integer [null=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Switch the row order in output from north-&gt;south to south-&gt;north</dd> 
<dt><b>-d</b></dt> 
<dd>Switch the depth order in output from bottom-&gt;top to top-&gt;bottom</dd> 
<dt><b>-i</b></dt> 
<dd>Binary data is of type integer</dd> 
<dt><b>-s</b></dt> 
<dd>Signed data (two’s complement)</dd> 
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
<dd>Name of binary 3D raster file to be imported</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output 3D raster map</dd> 
<dt><b>bytes</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of bytes per cell in binary file <br/> Options: <i>1, 2, 4, 8</i></dd> 
<dt><b>order</b>=<i>string</i></dt> 
<dd>Byte order in binary file <br/> Options: <i>big, little, native, swap</i> <br/> Default: <i>native</i></dd> 
<dt><b>north</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Northern limit of geographic region (outer edge)</dd> 
<dt><b>south</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Southern limit of geographic region (outer edge)</dd> 
<dt><b>east</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Eastern limit of geographic region (outer edge)</dd> 
<dt><b>west</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Western limit of geographic region (outer edge)</dd> 
<dt><b>bottom</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Bottom limit of geographic region (outer edge)</dd> 
<dt><b>top</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Top limit of geographic region (outer edge)</dd> 
<dt><b>rows</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of rows</dd> 
<dt><b>cols</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of columns</dd> 
<dt><b>depths</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of depths</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>Set Value to NULL</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.in.bin</i> allows a user to create a GRASS 3D raster map from a variety of binary 3D raster data formats.</p>
<p>The top, bottom, north, south, east, and west field values entered are the coordinates of the edges of the geographic region. The depths, rows and cols field values entered describe the dimensions of the matrix of data to follow. If the bytes field is entered incorrectly an error will be generated suggesting a closer bytes value.</p> <h2>NOTES</h2>
<p>The write order of the rows (north-&gt;south to south-&gt;north) and the write order of the depths (bottom-&gt;top to top-&gt;bottom) can be switched.</p>
<p>Have a look at r3.out.ascii to manual page that describes the internal layout of the 3D raster maps and the supported row and depth switch options.</p>
<p>Import of little and big endian byte order as well as signed and unsigned integer data types is supported.</p> <h2>EXAMPLES</h2>
<p>First we create a specific region and a 3D raster map that we will export with r3.out.bin and import again. <br/>
</p>
<pre>g.region w=0 e=180 s=0 n=90 b=0 t=100 res3=10
r3.mapcalc expr=&quot;test_out_bin_float = float(if(row() == 2, null(), row()))&quot;
r3.out.bin input=test_out_bin_float byte=4 null=-9999 \
    output=test_out_bin_float_native_b4.bin order=native
r3.in.bin output=test_in_bin_float byte=4 null=-9999 \
    input=test_out_bin_float_native_b4.bin order=native \
    bottom=0 top=100 west=0 east=180 south=0 north=90 \
    cols=18 rows=9 depths=10
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.out.bin,</i> <i>r3.in.ascii,</i> <i>r3.out.ascii</i> <i></i></p> <h2>AUTHORS</h2>
<p>Soren Gebbert, based on r.in.bin from Jacques Bouchard and Bob Covill</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.in.bin source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
