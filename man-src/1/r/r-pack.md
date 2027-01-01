---
title: "r.pack(1)"
name: "r-pack"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-pack/"
description: "r.pack – Exports a raster map as GRASS specific archive file"
---

<p><i></i><b>r.pack</b> - Exports a raster map as GRASS specific archive file</p> <h2>KEYWORDS</h2>
<p>raster, export, copying</p> <h2>SYNOPSIS</h2>
<p>r.pack r.pack --help r.pack [-c] input=name [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Switch the compression off</dd> 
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
<dd>Name of raster map to pack up</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (default is &lt;input&gt;.pack)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.pack</i> collects raster map elements and support files and compressed them using <i>gzip</i> algorithm for copying. The resulting packed file can be afterwards unpacked within a GRASS session by <i>r.unpack</i>. Since the selected raster map is not exported but natively stored, the current region is not respected. Hence <i>r.pack</i> stores the entire raster map.</p> <h2>NOTES</h2>
<p>By default, the name of the pack file is determined from the <b>input</b> parameter. Optionally a different name can be given by <b>output</b> parameter. Currently only 2D raster maps are supported.</p> <h2>EXAMPLE</h2>
<p>Pack up the entire raster map <i>aspect</i> into <i>aspect.pack</i> file: <br/>
</p>
<pre>r.pack input=aspect
</pre>
<p>The packed raster map file <i>aspect.pack</i> can afterwards be unpacked by <br/>
</p>
<pre>r.unpack input=aspect.pack
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.unpack,</i> <i>r.in.gdal,</i> <i>g.copy,</i> <i>r.proj,</i> <i>v.unpack</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original Bash script written by Hamish Bowman, Otago University, New Zealand <br/> Converted to Python and updated for GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: r.pack source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
