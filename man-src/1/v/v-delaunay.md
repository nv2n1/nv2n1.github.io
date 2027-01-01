---
title: "v.delaunay(1)"
name: "v-delaunay"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-delaunay/"
description: "v.delaunay – Creates a Delaunay triangulation from an input vector map containing points or centroids."
---

<p><i></i><b>v.delaunay</b> - Creates a Delaunay triangulation from an input vector map containing points or centroids.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, triangulation</p> <h2>SYNOPSIS</h2>
<p>v.delaunay v.delaunay --help v.delaunay [-rl] input=name [layer=string] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Use only points in current region</dd> 
<dt><b>-l</b></dt> 
<dd>Output triangulation as a graph (lines), not areas</dd> 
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
</dl><h2>DESCRIPTION</h2>
<p><i>v.delaunay</i> uses an existing vector points map (<b>input</b>) to create a Delaunay triangulation vector map (<b>output</b>).</p>
<p>Delaunay triangulation example (red-yellow points are the data points from which the triangulation was generated):</p> <h2>EXAMPLE</h2>
<p>Commands used with the North Carolina dataset to create the above figure (subset shown in figure). <br/>
</p>
<pre>g.region n=220750 s=219950 w=638300 e=639000 -p
v.delaunay input=elev_lid792_randpts output=elev_lid792_randpts_delaunay
</pre> <h2>REFERENCES</h2>
<p><i>Leonid Guibas and Jorge Stolfi, (1985). Primitives for the</i> <i>Manipulation of General Subdivisions and the Computation of</i> <i>Voronoi Diagrams, ACM Transactions on Graphics, Vol 4, No. 2,</i> <i>April 1985, Pages 74-123</i> <i></i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.voronoi,</i> <i>v.hull</i> <i></i></p>
<p>Delaunay triangulation (Wikipedia)</p> <h2>AUTHORS</h2>
<p>Martin Pavlovsky, Google Summer of Code 2008, Student <br/> Paul Kelly, Mentor <br/> Based on &quot;dct&quot; by Geoff Leach, Department of Computer Science, RMIT.</p> <h2>SOURCE CODE</h2>
<p>Available at: v.delaunay source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
