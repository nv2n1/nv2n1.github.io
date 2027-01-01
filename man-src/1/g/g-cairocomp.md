---
title: "g.cairocomp(1)"
name: "g-cairocomp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-cairocomp/"
description: "g.cairocomp – Overlays multiple X Pixmaps."
---

<p><i></i><b>g.cairocomp</b> - Overlays multiple X Pixmaps.</p> <h2>KEYWORDS</h2>
<p>general, display</p> <h2>SYNOPSIS</h2>
<p>g.cairocomp g.cairocomp --help g.cairocomp [-d] input=name[,name,...] output=name [visual=integer] [screen=integer] [opacity=float[,float,...]] width=integer height=integer [bgcolor=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Do not composite; just delete input Pixmaps</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input file(s)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output file</dd> 
<dt><b>visual</b>=<i>integer</i></dt> 
<dd>Output Visual XID</dd> 
<dt><b>screen</b>=<i>integer</i></dt> 
<dd>Output screen</dd> 
<dt><b>opacity</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Layer opacities</dd> 
<dt><b>width</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Image width</dd> 
<dt><b>height</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Image height</dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color (R:G:B:A) <br/> Either a standard color name or R:G:B triplet</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.cairocomp</i> isn’t meant for end users.</p>
<p><i>g.cairocomp</i> is similar to <i>g.pnmcomp</i>, except that it works with X Pixmaps instead of PNM files.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.pnmcomp</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: g.cairocomp source code (history)</p>
<p>Latest change: Thursday May 08 14:35:40 2025 in commit: 9528b1e38ba37992c1597a979dc3efbb07b74ec5</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
