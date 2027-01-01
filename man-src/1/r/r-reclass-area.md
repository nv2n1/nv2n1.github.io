---
title: "r.reclass.area(1)"
name: "r-reclass-area"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-reclass-area/"
description: "r.reclass.area – Reclasses a raster map greater or less than user specified area size (in hectares)."
---

<p><i></i><b>r.reclass.area</b> - Reclasses a raster map greater or less than user specified area size (in hectares).</p> <h2>KEYWORDS</h2>
<p>raster, statistics, aggregation</p> <h2>SYNOPSIS</h2>
<p>r.reclass.area r.reclass.area --help r.reclass.area [-cd] input=name output=name value=float mode=string [method=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Input map is clumped</dd> 
<dt><b>-d</b></dt> 
<dd>Clumps including diagonal neighbors</dd> 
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
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>value</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Value option that sets the area size limit (in hectares)</dd> 
<dt><b>mode</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Lesser or greater than specified value <br/> Options: <i>lesser, greater</i></dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Method used for reclassification <br/> Options: <i>reclass, rmarea</i> <br/> Default: <i>reclass</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.reclass.area</i> reclasses a raster map greater or less than a user specified area size (in hectares).</p>
<p>If the <b>-c</b> flag is used, <i>r.reclass.area</i> will skip the creation of a clumped raster and assume that the input raster is already clumped.</p> <h2>EXAMPLES</h2>
<p>In this example, the ZIP code map in the North Carolina sample dataset is filtered for large areas (removing smaller areas from the map). <br/>
</p>
<pre>g.region raster=zipcodes -p
r.report zipcodes unit=h
</pre>
<p>Extract only areas greater than 2000 ha, NULL otherwise: <br/>
</p>
<pre>r.reclass.area input=zipcodes output=zipcodes_larger2000ha mode=greater value=2000
r.report zipcodes_larger2000ha unit=h
</pre><p><i>Figure: r.reclass.area method=reclass</i> In this example, the ZIP code map in the North Carolina sample dataset is filtered for smaller areas which are substituted with the value of the respective adjacent area with largest shared boundary. Reclass by substitutional removing of areas minor of 1000 ha: <br/>
</p>
<pre>r.reclass.area input=zipcodes output=zipcodes_minor1000ha mode=lesser value=1000 method=rmarea
</pre><p><i>Figure: r.reclass.area method=rmarea</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.reclass,</i> <i>r.clump,</i> <i>r.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>NRCS, <br/> Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: r.reclass.area source code (history)</p>
<p>Latest change: Thursday May 22 05:23:53 2025 in commit: 199e858c3770ff4c3b2b6ad073c1374169adbece</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
