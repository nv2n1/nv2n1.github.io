---
title: "v.to.lines(1)"
name: "v-to-lines"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-to-lines/"
description: "v.to.lines – Converts vector polygons or points to lines."
---

<p><i></i><b>v.to.lines</b> - Converts vector polygons or points to lines.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, area, line, point</p> <h2>SYNOPSIS</h2>
<p>v.to.lines v.to.lines --help v.to.lines input=name output=name [method=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Method used for point interpolation <br/> Options: <i>delaunay</i> <br/> Default: <i>delaunay</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.to.lines</i> converts vector polygons (boundaries) to lines as well as vector points to lines via triangulations.</p> <h2>NOTES</h2>
<p><i>v.to.lines</i> is able to convert point data (via triangulation) and areas to lines (via boundary to line conversion). This script is a wrapper script to <i>v.category</i>, <i>v.delaunay</i>, and <i>v.edit</i>.</p>
<p>In order to convert an ordered list of coordinates (ASCII table with x,y[,z] coordinates) into vector lines, use <i>v.in.lines</i>.</p> <h2>EXAMPLES</h2>
<p>The examples are for the North Carolina sample dataset:</p> <h3>Area to line conversion</h3>
<pre>v.to.lines input=boundary_municp output=boundary_municp_lines
</pre> <h3>Point to line conversion</h3>
<pre>v.to.lines input=geodetic_pts output=geodetic_pts_lines
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.category,</i> <i>v.delaunay,</i> <i>v.edit,</i> <i>v.in.lines,</i> <i>v.to.points,</i> <i>v.type</i> <i></i></p> <h2>AUTHOR</h2>
<p>Luca Delucchi, Fondazione Edmund Mach</p> <h2>SOURCE CODE</h2>
<p>Available at: v.to.lines source code (history)</p>
<p>Latest change: Tuesday Jan 13 09:49:07 2026 in commit: d2ee7c143d35d150a935150c80bdabcb45c7ac3a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
