---
title: "r.unpack(1)"
name: "r-unpack"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-unpack/"
description: "r.unpack – Imports a GRASS specific raster archive file (packed with r.pack) as a raster map"
---

<p><i></i><b>r.unpack</b> - Imports a GRASS specific raster archive file (packed with r.pack) as a raster map</p> <h2>KEYWORDS</h2>
<p>raster, import, copying</p> <h2>SYNOPSIS</h2>
<p>r.unpack r.unpack --help r.unpack [-op] input=name.pack [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-o</b></dt> 
<dd>Override projection check (use current projects’s CRS) <br/> Assume that the dataset has same coordinate reference system as the current project</dd> 
<dt><b>-p</b></dt> 
<dd>Print projection information of input pack file and exit</dd> 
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
<dt><b>input</b>=<i>name.pack</i> <b>[required]</b></dt> 
<dd>Name of input pack file</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output raster map (default: taken from input file internals)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.unpack</i> allows unpacking raster maps packed by <i>r.pack</i>.</p> <h2>NOTES</h2>
<p>Name of the raster map is determined by default from pack file internals. Optionally the name can be given by <b>output</b> parameter. Currently only 2D raster maps are supported.</p> <h2>EXAMPLE</h2>
<p>Pack up raster map <i>aspect</i> into <i>aspect.pack</i> file. <br/>
</p>
<pre>r.pack input=aspect
</pre>
<p>the raster map can be afterwards unpacked by <br/>
</p>
<pre>r.unpack input=aspect.pack
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.pack,</i> <i>r.in.gdal,</i> <i>v.pack</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original Bash script written by Hamish Bowman, Otago University, New Zealand as GRASS AddOns <br/> Converted to Python and updated for GRASS 7 by Martin Landa, CTU in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: r.unpack source code (history)</p>
<p>Latest change: Tuesday Nov 11 15:17:03 2025 in commit: 59f1608a354cb5e6c1a7a5cc477633b8632d1774</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
