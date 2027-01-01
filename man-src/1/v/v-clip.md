---
title: "v.clip(1)"
name: "v-clip"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-clip/"
description: "v.clip – Extracts features of input map which overlay features of clip map."
---

<p><i></i><b>v.clip</b> - Extracts features of input map which overlay features of clip map.</p> <h2>KEYWORDS</h2>
<p>vector, clip, area</p> <h2>SYNOPSIS</h2>
<p>v.clip v.clip --help v.clip [-dr] input=name clip=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Do not dissolve clip map</dd> 
<dt><b>-r</b></dt> 
<dd>Clip by region</dd> 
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
<dd>Name of vector map to be clipped <br/> Or data source for direct OGR access</dd> 
<dt><b>clip</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of clip vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.clip</i> module enables extracting those features of input vector map, which overlay features of clip map, as well as their storing in a new vector map.</p>
<p>In default, boundaries of clip map are dissolved before clipping. Alternatively, flag <b>-d</b> can be ticked to retain the boundaries of clip map. Flag <b>-r</b> facilitates clipping by current computational region.</p>
<p>It is possible to clip vector maps consisting of points, lines, areas or combinations of these. However, the current version does not fully support clipping of mixed geometry containing points. In such a case, the output map will only store clipped lines and/or areas.</p> <h2>NOTES</h2>
<p><i>v.clip</i> is a front-end to <i>v.overlay</i>, as well as <i>v.select</i>. Clipping of areas and/or lines can be achieved using <i>v.overlay</i>. Clipping of points can be performed with <i>v.select</i>.</p> <h2>EXAMPLES</h2> <h3>Basic use</h3>
<p>Clip railroads by counties Wake and Johnston in North Carolina (North Carolina data set). <br/>
</p>
<pre>v.extract input=boundary_county where=&quot;NAME=’WAKE’ OR NAME=’JOHNSTON’&quot; output=county_WAKE_JOHNSTON
v.clip input=railroads clip=county_WAKE_JOHNSTON output=railroads_WAKE_JOHNSTON
</pre><p><i>Figure: v.clip example - basic use</i></p> <h3>Retain boundaries of clip map</h3>
<pre>v.clip -d input=railroads clip=county_WAKE_JOHNSTON output=railroads_WAKE_JOHNSTON
</pre> <h3>Clip by current computational region</h3>
<p>Clip hospitals by computational region adjusted to counties Wake and Johnston in North Carolina (North Carolina data set). It is not obligatory to enter name of clip map. In case it is stated, the clip map will be omitted. <br/>
</p>
<pre>v.extract input=boundary_county where=&quot;NAME=’WAKE’ OR NAME=’JOHNSTON’&quot; output=county_WAKE_JOHNSTON
v.clip -r input=hospitals output=hospitals_clip
</pre><p><i>Figure: v.clip example - clip by computational region</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.overlay,</i> <i>v.select,</i> <i>v.dissolve,</i> <i>v.in.region</i> <i></i></p> <h2>AUTHOR</h2>
<p>Zofie Cimburova, GeoForAll Lab, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.clip source code (history)</p>
<p>Latest change: Wednesday May 21 14:24:15 2025 in commit: 86e588ac7ef1d6db04e5f405c5ab080bb08bc37b</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
