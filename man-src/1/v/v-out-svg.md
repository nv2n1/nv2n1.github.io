---
title: "v.out.svg(1)"
name: "v-out-svg"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-out-svg/"
description: "v.out.svg – Exports a vector map to SVG file."
---

<p><i></i><b>v.out.svg</b> - Exports a vector map to SVG file.</p> <h2>KEYWORDS</h2>
<p>vector, export, output</p> <h2>SYNOPSIS</h2>
<p>v.out.svg v.out.svg --help v.out.svg input=name [layer=string] output=name type=string [precision=integer] [attribute=name[,name,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name for SVG output file</dd> 
<dt><b>type</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Output type <br/> Defines which feature-type will be extracted <br/> Options: <i>poly, line, point</i> <br/> Default: <i>poly</i></dd> 
<dt><b>precision</b>=<i>integer</i></dt> 
<dd>Coordinate precision <br/> Default: <i>6</i></dd> 
<dt><b>attribute</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Attribute(s) to include in output SVG</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.out.svg</i> converts GRASS vector data to SVG (Scalable Vector Graphics) code notation. In particular, it</p> <ul> <li>converts GRASS line, boundary, area, point, centroid objects to SVG &lt;path /&gt;, &lt;circle /&gt; elements,</li> <li>reduces coordinate precision in SVG-output to save bandwidth,</li> <li>extracts GRASS attributes to gg:name=&quot;value&quot; attributes.</li>
</ul><p>The <i>precision</i> parameter controls the number of decimals for coordinates output (<i>precision=0</i> corresponds to integer precision in the output SVG file).</p><h2>EXAMPLE</h2>
<p>Export <b>polygons</b> from GRASS vector map soils (Spearfish sample data) to SVG format: <br/>
</p>
<pre>v.out.svg input=soils output=/tmp/output.svg type=poly
</pre>
<p>Export <b>lines</b> from GRASS vector map t_hydro (Spearfish sample data) to SVG format, set coordinate precision to 0: <br/>
</p>
<pre>v.out.svg input=t_hydro output=/tmp/output.svg type=line precision=0
</pre>
<p>Export <b>points</b> from GRASS vector map archsites (Spearfish sample data) to SVG format, include attribute <b>str1</b> (name): <br/>
</p>
<pre>v.out.svg input=archsites output=/tmp/output.svg type=point precision=0 attrib=str1
</pre> <h2>REFERENCES</h2> <ul> <li>Module v.out.svg at svg.cc</li> <li>SVG (Scalable Vector Graphics) at w3c.org</li>
</ul> <h2>SEE ALSO</h2>
<p><i>v.out.ogr</i></p> <h2>AUTHOR</h2>
<p>Klaus Foerster (klaus svg.cc), Innsbruck, Austria</p> <h2>SOURCE CODE</h2>
<p>Available at: v.out.svg source code (history)</p>
<p>Latest change: Friday Sep 05 13:39:09 2025 in commit: f2d027ab71b4f30ff9b8f9e997af30f262070a32</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
