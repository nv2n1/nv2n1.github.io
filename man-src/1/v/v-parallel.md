---
title: "v.parallel(1)"
name: "v-parallel"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-parallel/"
description: "v.parallel – Creates parallel line to input vector lines."
---

<p><i></i><b>v.parallel</b> - Creates parallel line to input vector lines.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, buffer, line</p> <h2>SYNOPSIS</h2>
<p>v.parallel v.parallel --help v.parallel [-rb] input=name [layer=string] output=name distance=float [minordistance=float] [angle=float] side=string [tolerance=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Make outside corners round</dd> 
<dt><b>-b</b></dt> 
<dd>Create buffer-like parallel lines</dd> 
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
<dd>Name for output vector map</dd> 
<dt><b>distance</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Offset along major axis in map units <br/> Options: <i>0-100000000</i></dd> 
<dt><b>minordistance</b>=<i>float</i></dt> 
<dd>Offset along minor axis in map units <br/> Options: <i>0-100000000</i></dd> 
<dt><b>angle</b>=<i>float</i></dt> 
<dd>Angle of major axis in degrees <br/> Default: <i>0</i></dd> 
<dt><b>side</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Side <br/> Options: <i>left, right, both</i> <br/> Default: <i>right</i> <br/> <b>left</b>: Parallel line is on the left <br/> <b>right</b>: Parallel line is on the right <br/> <b>both</b>: Parallel lines on both sides</dd> 
<dt><b>tolerance</b>=<i>float</i></dt> 
<dd>Tolerance of arc polylines in map units <br/> Options: <i>0-100000000</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.parallel</i> creates parallel lines to the input vector lines which can be used as half-buffers.</p> <h2>NOTES</h2>
<p>Usage of <b>-b</b> flag will overrule the <b>side</b> parameter.</p> <h2>KNOWN ISSUES</h2>
<p>There is a problem with side-offset parallel line generation for inside corners. To avoid this problem, the <b>-b</b> flag might be used.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.buffer</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek <br/> Rewritten by Rosen Matev (with support through the Google Summer of Code program 2008)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.parallel source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
