---
title: "d.out.file(1)"
name: "d-out-file"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-out-file/"
description: "d.out.file – Saves the contents of the active display monitor to a graphics file."
---

<p><i></i><b>d.out.file</b> - Saves the contents of the active display monitor to a graphics file.</p> <h2>KEYWORDS</h2>
<p>display, export, output</p> <h2>SYNOPSIS</h2>
<p>d.out.file d.out.file --help d.out.file output=name format=string [size=width,height] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output file</dd> 
<dt><b>format</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Graphics file format <br/> Options: <i>png, jpg, bmp, gif, tif</i> <br/> Default: <i>png</i></dd> 
<dt><b>size</b>=<i>width,height</i></dt> 
<dd>Width and height of output image</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.out.file</i> saves the content of the currently selected monitor into graphic file. The active monitor can be selected with <i>d.mon</i>. <i>d.out.file</i> can be run from GUI Console tab, too.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.redraw,</i> <i>d.erase,</i> <i>d.rast,</i> <i>d.vect,</i> <i>d.mon</i> <i></i></p> <h2>AUTHOR</h2>
<p>Anna Petrasova, NCSU GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: d.out.file source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
