---
title: "v.hull(1)"
name: "v-hull"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-hull/"
description: "v.hull – Produces a 2D/3D convex hull for a given vector map."
---

<p><i></i><b>v.hull</b> - Produces a 2D/3D convex hull for a given vector map.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, 3D</p> <h2>SYNOPSIS</h2>
<p>v.hull v.hull --help v.hull [-rf] input=name [layer=string] output=name [cats=range] [where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Limit to current region</dd> 
<dt><b>-f</b></dt> 
<dd>Create a ’flat’ 2D hull even if the input is 3D points</dd> 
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
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.hull</i> computes the convex hull of a vector map and outputs the convex hull polygon as a vector area map. The convex hull, or convex envelope, for an object or a set of objects is the minimal convex set containing the given objects. This module creates a vector polygon containing all vector points or lines of the input map.</p>
<p>In the case of 3D input points, the hull will be a 3D hull as well, unless the user specifies the <b>-f</b> flag. The 3D hull will be composed of triangular faces. <br/> Fig: Convex hull polygon created with <i>v.hull</i></p> <h2>NOTES</h2>
<p>In order to use the <b>where</b> option the <b>layer</b> option must be set to a positive number (the default is ’-1’ for ’all layers’), otherwise all points from all layers will be used and the <b>cats</b> and <b>where</b> options will be ignored.</p> <h2>EXAMPLE</h2>
<p>Example of <i>v.hull</i> 3D output (using two random 3D point clouds, North Carolina sample data set): <br/>
</p>
<pre>g.region rural_1m -p
r.mapcalc &quot;zero = 0&quot;
v.random -z output=random3d_a n=10 zmin=0 zmax=200
v.random -z output=random3d_b n=15 zmin=400 zmax=600
v.hull input=random3d_a output=random3d_a_hull
v.hull input=random3d_b output=random3d_b_hull
d.mon wx0
d.vect random3d_a_hull
d.vect random3d_a color=red
d.vect random3d_b_hull
d.vect random3d_b color=red
# 3D view in wxGUI (g.gui)
</pre><p>Fig: Convex hull in 3D from 3D points created with <i>v.hull</i></p> <h2>REFERENCES</h2> <ul> <li>M. de Berg, M. van Kreveld, M. Overmars, O. Schwarzkopf, (2000). Computational geometry, chapter 1.1, 2-8.</li> <li>J. O’Rourke, (1998). Computational Geometry in C (Second Edition), chapter 4.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>v.delaunay</i> <i></i></p> <h2>AUTHORS</h2>
<p>Andrea Aime, Modena, Italy <br/> Markus Neteler, ITC-irst (update to 5.7) <br/> Benjamin Ducke, CAU Kiel (3D hull support) <br/> Martin Landa, CTU in Prague, Czech Republic (vector lines support)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.hull source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
