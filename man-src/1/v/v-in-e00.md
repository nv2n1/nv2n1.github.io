---
title: "v.in.e00(1)"
name: "v-in-e00"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-e00/"
description: "v.in.e00 – Imports E00 file into a vector map."
---

<p><i></i><b>v.in.e00</b> - Imports E00 file into a vector map.</p> <h2>KEYWORDS</h2>
<p>vector, import, E00</p> <h2>SYNOPSIS</h2>
<p>v.in.e00 v.in.e00 --help v.in.e00 input=name type=string[,string,...] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input E00 file</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Input feature type <br/> Options: <i>point, line, area</i> <br/> Default: <i>point</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.e00</i> imports ASCII and binary E00 vector maps into GRASS.</p> <h2>NOTES</h2>
<p>Sometimes an .e00 coverage consists of multiple files, where a single data set is contained as a series of files named filename.e00, filename.e01, filename.e02 etc. The user must take care to download them all, the scripts automatically detects the presence of such multiple files.</p> <h2>REFERENCES</h2>
<p>AVCE00 library (providing ’avcimport’ and ’e00conv’) <br/> OGR vector library</p> <h2>SEE ALSO</h2>
<p><i>v.in.ogr</i></p> <h2>AUTHORS</h2>
<p>Markus Neteler, Otto Dassau, GDF Hannover bR, Germany</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.e00 source code (history)</p>
<p>Latest change: Tuesday Nov 11 15:17:03 2025 in commit: 59f1608a354cb5e6c1a7a5cc477633b8632d1774</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
