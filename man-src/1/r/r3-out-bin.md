---
title: "r3.out.bin(1)"
name: "r3-out-bin"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-out-bin/"
description: "r3.out.bin – Exports a GRASS 3D raster map to a binary array."
---

<p><i></i><b>r3.out.bin</b> - Exports a GRASS 3D raster map to a binary array.</p> <h2>KEYWORDS</h2>
<p>raster3d, export, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.out.bin r3.out.bin --help r3.out.bin [-rdi] input=name output=name [null=float] bytes=integer [order=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Switch the row order in output from north-&gt;south to south-&gt;north</dd> 
<dt><b>-d</b></dt> 
<dd>Switch the depth order in output from bottom-&gt;top to top-&gt;bottom</dd> 
<dt><b>-i</b></dt> 
<dd>Write data as integer</dd> 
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
<dd>Name of input 3D raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output file</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>Value to write out for null <br/> Default: <i>0</i></dd> 
<dt><b>bytes</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of bytes per cell in binary file <br/> Options: <i>1, 2, 4, 8</i></dd> 
<dt><b>order</b>=<i>string</i></dt> 
<dd>Output byte order <br/> Options: <i>big, little, native, swap</i> <br/> Default: <i>native</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>r3.out.bin</i> program exports a GRASS 3D raster map to a binary array file. Optionally, output can be send to standard output (stdout) for direct input (pipe) into other applications. Data is exported according to the original GRASS 3D raster type (float, double).</p> <h2>NOTES</h2>
<p>The write order of the rows (north-&gt;south to south-&gt;north) and the write order of the depths (bottom-&gt;top to top-&gt;bottom) can be switched.</p>
<p>The region parameters are printed to stderr when setting the verbose flag. Export of little and big endian byte order is supported.</p>
<p>Have a look at r3.out.ascii manual page that describes the internal layout of the 3D raster maps and the supported row and depth switch options.</p> <h2>EXAMPLES</h2>
<p>Have a look at the examples in r3.in.bin.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.in.bin,</i> <i>r3.in.ascii</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, based on r.out.bin from Bob Covill and Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.out.bin source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
