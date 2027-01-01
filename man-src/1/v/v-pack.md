---
title: "v.pack(1)"
name: "v-pack"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-pack/"
description: "v.pack – Exports a vector map as GRASS specific archive file"
---

<p><i></i><b>v.pack</b> - Exports a vector map as GRASS specific archive file</p> <h2>KEYWORDS</h2>
<p>vector, export, copying</p> <h2>SYNOPSIS</h2>
<p>v.pack v.pack --help v.pack [-c] input=name [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of vector map to pack up</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (default is &lt;input&gt;.pack)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.pack</i> collects (packs) vector map elements and support files in GRASS Database and creates an compressed file using <i>gzip</i> algorithm. This file can be used to copy the vector map to another machine. The packed file can be afterwards unpacked by <i>v.unpack</i>.</p> <h2>NOTES</h2>
<p>Name of the pack file is determined by default from <b>input</b> parameter. Optionally the name can be given by <b>output</b> parameter.</p> <h2>EXAMPLE</h2>
<p>Pack up vector map <i>random_point</i> into <i>random_point.pack</i> file. <br/>
</p>
<pre>v.pack input=random_point
</pre>
<p>the vector map can be afterwards unpacked by <br/>
</p>
<pre>v.unpack input=random_point.pack
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.unpack,</i> <i>v.in.ogr,</i> <i>g.copy,</i> <i>v.proj,</i> <i>r.unpack</i> <i></i></p> <h2>AUTHOR</h2>
<p>Luca Delucchi, Fondazione E. Mach (Italy), based on the <i>r.pack</i> code</p> <h2>SOURCE CODE</h2>
<p>Available at: v.pack source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
