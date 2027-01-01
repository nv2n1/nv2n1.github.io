---
title: "v.unpack(1)"
name: "v-unpack"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-unpack/"
description: "v.unpack – Imports a GRASS specific vector archive file (packed with v.pack) as a vector map"
---

<p><i></i><b>v.unpack</b> - Imports a GRASS specific vector archive file (packed with v.pack) as a vector map</p> <h2>KEYWORDS</h2>
<p>vector, import, copying</p> <h2>SYNOPSIS</h2>
<p>v.unpack v.unpack --help v.unpack [-op] input=name.pack [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name for output vector map <br/> Default: taken from input file internals</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.unpack</i> allows unpacking vector maps packed by <i>v.pack</i>.</p> <h2>NOTES</h2>
<p>Name of the vector map is determined by default from pack file internals. Optionally the name can be given by <b>output</b> parameter.</p> <h2>EXAMPLE</h2>
<p>Pack up vector map <i>random_point</i> into <i>random_point.pack</i> file. <br/>
</p>
<pre>v.pack input=random_point
</pre>
<p>the vector map can be afterwards unpacked by <br/>
</p>
<pre>v.unpack input=random_point.pack
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.pack,</i> <i>v.in.ogr,</i> <i>r.pack</i> <i></i></p> <h2>AUTHOR</h2>
<p>Luca Delucchi, Fondazione E. Mach (Italy), based on the <i>r.unpack</i> code</p> <h2>SOURCE CODE</h2>
<p>Available at: v.unpack source code (history)</p>
<p>Latest change: Tuesday Nov 11 15:17:03 2025 in commit: 59f1608a354cb5e6c1a7a5cc477633b8632d1774</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
