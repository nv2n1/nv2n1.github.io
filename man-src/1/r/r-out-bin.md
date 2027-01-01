---
title: "r.out.bin(1)"
name: "r-out-bin"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-bin/"
description: "r.out.bin – Exports a GRASS raster to a binary array."
---

<p><i></i><b>r.out.bin</b> - Exports a GRASS raster to a binary array.</p> <h2>KEYWORDS</h2>
<p>raster, export, output</p> <h2>SYNOPSIS</h2>
<p>r.out.bin r.out.bin --help r.out.bin [-ifhbs] input=string [output=string] [null=float] [bytes=integer] [order=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Generate integer output</dd> 
<dt><b>-f</b></dt> 
<dd>Generate floating-point output</dd> 
<dt><b>-h</b></dt> 
<dd>Export array with GMT compatible header</dd> 
<dt><b>-b</b></dt> 
<dd>Generate BIL world and header files</dd> 
<dt><b>-s</b></dt> 
<dd>Byte swap output</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>string</i></dt> 
<dd>Name for output binary map (use output=- for stdout)</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>Value to write out for null <br/> Default: <i>0</i></dd> 
<dt><b>bytes</b>=<i>integer</i></dt> 
<dd>Number of bytes per cell <br/> Options: <i>1, 2, 4, 8</i></dd> 
<dt><b>order</b>=<i>string</i></dt> 
<dd>Output byte order <br/> Options: <i>big, little, native, swap</i> <br/> Default: <i>native</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>r.out.bin</i> program exports a GRASS raster map to a binary array file. Optionally, output can be sent to standard output (stdout) for direct input (pipe) into other applications. Data is exported according to the original GRASS raster type (e.g. float). If the &quot;-i&quot; flag is specified, an integer array is output. The region parameters are printed to stderr.</p> <h2>NOTES</h2>
<p>With the -h flag, data can be directly used by GMT as Grid Format 1 (float) or 2 (short). For example: <br/>
</p>
<pre>r.out.bin -h input=grass.raster output=new.grd
grdinfo new.grd=1 (if float)
</pre>
<p>Exported data can be piped directly into the GMT program xyz2grd. <br/>
</p>
<pre>r.out.bin input=grass.raster output=- | xyz2grd -R....  -ZTLf -
</pre>
<p>The example uses the GMT program xyz2grd with the -ZTLf flag indicating that a float array was output.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.in.bin,</i> <i>r.in.ascii,</i> <i>r.in.gdal,</i> <i>r.out.ascii</i> <i></i></p> <h2>AUTHOR</h2>
<p>This program is derived from <i>r.out.ascii</i> with a few modifications. <br/> Author: Bob Covill</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.bin source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
