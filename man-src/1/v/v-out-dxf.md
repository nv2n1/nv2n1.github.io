---
title: "v.out.dxf(1)"
name: "v-out-dxf"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-out-dxf/"
description: "v.out.dxf – Exports vector map to DXF file format."
---

<p><i></i><b>v.out.dxf</b> - Exports vector map to DXF file format.</p> <h2>KEYWORDS</h2>
<p>vector, export, output, DXF</p> <h2>SYNOPSIS</h2>
<p>v.out.dxf v.out.dxf --help v.out.dxf input=name [layer=string] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for DXF output file</dd>
</dl><h2>DESCRIPTION</h2>
<p>The GRASS program <i>v.out.dxf</i> conversion program generates an ASCII DXF (AutoCAD) file from a GRASS vector. The output file is placed in the user’s current working directory unless the user specifies a full pathname for the <i>output</i>.</p> <h2>NOTES</h2>
<p>DXF files output by AutoCAD have the suffix .dxf</p> <h2>REFERENCES</h2>
<p>AutoCad DXF (from Wikipedia, the free encyclopedia)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.in.dxf</i> <i></i></p>
<p><i>Introduction to GRASS vector map processing</i></p> <h2>AUTHORS</h2>
<p>Charles Ehlschlaeger, U.S. Army Construction Engineering Research Laboratory, <br/> wrote original <i>v.out.dxf</i> program in 4/89.</p>
<p>Update to GRASS 5.7 Radim Blazek, 10/2004</p> <h2>SOURCE CODE</h2>
<p>Available at: v.out.dxf source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
