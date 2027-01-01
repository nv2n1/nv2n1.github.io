---
title: "v.type(1)"
name: "v-type"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-type/"
description: "v.type – Changes type of vector features."
---

<p><i></i><b>v.type</b> - Changes type of vector features.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, editing, area, line, point</p> <h2>SYNOPSIS</h2>
<p>v.type v.type --help v.type input=name [layer=string] output=name from_type=string to_type=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>from_type</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Feature type to convert from <br/> Options: <i>point, line, boundary, centroid, face, kernel</i> <br/> Default: <i>line</i></dd> 
<dt><b>to_type</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Feature type to convert to <br/> Options: <i>point, line, boundary, centroid, face, kernel</i> <br/> Default: <i>boundary</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.type</i> changes the type of geometry primitives.</p>
<p>The following vector object types are defined in GRASS:</p> <ul> <li>point: a point;</li> <li>line: a directed sequence of connected vertices with two endpoints called nodes;</li> <li>boundary: the border line describing an area;</li> <li>centroid: a point within a closed ring of boundaries;</li> <li>area: the topological composition of a closed ring of boundaries and a centroid;</li> <li>face: a 3D area;</li> <li>kernel: a 3D centroid in a volume (not yet implemented);</li> <li>volume: a 3D corpus, the topological composition of faces and kernel (not yet implemented).</li>
</ul> <p>Lines and boundaries can be composed of multiple vertices.</p>
<p>Area topology also holds information about isles. These isles are located within that area, not touching the boundaries of the outer area. Isles are holes inside the area, and can consist of one or more areas. They are used internally to maintain correct topology for areas.</p> <h2>EXAMPLES</h2>
<p><i>Convert lines to area boundaries</i> <br/>
</p>
<pre>v.type input=map_l output=map_b from_type=line to_type=boundary
</pre>
<p>In order to create areas, centroids must be added with <b>v.centroids</b>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.centroids,</i> <i>v.to.points</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.type source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
