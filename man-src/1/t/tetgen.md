---
title: "tetgen(1)"
name: "tetgen"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tetgen/"
description: "tetgen – A Quality Tetrahedral Mesh Generator"
---

<p>tetgen – A Quality Tetrahedral Mesh Generator</p> <h2>SYNOPSIS</h2>
<pre><code>tetgen [-pq__a__AriYMS__T__dzjo_fengGOJBNEFICQVvh] file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>tetgen</b> command. Full documentation is available online: http://tetgen.berlios.de/</p>
<p><b>tetgen</b> generates the Delaunay tetrahedralization, Voronoi diagram, and convex hull for three-dimensional point sets, generates the constrained Delaunay tetrahedralizations and quality tetrahedral meshes for three-dimensional domains with piecewise linear boundary.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the online documentation.</p>

<dl> 
<dt><b>-p</b> </dt> 
<dd>Tetrahedralizes a picecwise linear complex (.poly or .smesh file).</dd> 
<dt><b>-q</b> </dt> 
<dd>Quality mesh generation. A minimum radius-edge ratio may be specifyed (default 2.0).</dd> 
<dt><b>-a</b> </dt> 
<dd>Applies a maximum tetrahedron volume constraint.</dd> 
<dt><b>-A</b> </dt> 
<dd>Assigns attributes to identify tetrahedra in certain regions.</dd> 
<dt><b>-r</b> </dt> 
<dd>Reconstructs/Refines a previously generated mesh.</dd> 
<dt><b>-Y</b> </dt> 
<dd>Suppresses boundary facets/segments splitting.</dd> 
<dt><b>-i</b> </dt> 
<dd>Inserts a list of additional points into mesh.</dd> 
<dt><b>-M</b> </dt> 
<dd>Does not merge coplanar facets.</dd> 
<dt><b>-T</b> </dt> 
<dd>Set a tolerance for coplanar test (default 1e-8).</dd> 
<dt><b>-d</b> </dt> 
<dd>Detect intersections of PLC facets.</dd> 
<dt><b>-z</b> </dt> 
<dd>Numbers all output items starting from zero.</dd> 
<dt><b>-j</b> </dt> 
<dd>Jettison unused vertices from output .node file.</dd> 
<dt><b>-o2</b> </dt> 
<dd>Generates second-order subparametric elements.</dd> 
<dt><b>-f</b> </dt> 
<dd>Outputs faces (including non-boundary faces) to .face file.</dd> 
<dt><b>-e</b> </dt> 
<dd>Outputs subsegments to .edge file.</dd> 
<dt><b>-n</b> </dt> 
<dd>Outputs tetrahedra neighbors to .neigh file.</dd> 
<dt><b>-g</b> </dt> 
<dd>Outputs mesh to .mesh file for viewing by Medit.</dd> 
<dt><b>-G</b> </dt> 
<dd>Outputs mesh to .msh file for viewing by Gid.</dd> 
<dt><b>-O</b> </dt> 
<dd>Outputs mesh to .off file for viewing by Geomview.</dd> 
<dt><b>-B</b> </dt> 
<dd>Suppresses output of boundary information.</dd> 
<dt><b>-N</b> </dt> 
<dd>Suppresses output of .node file.</dd> 
<dt><b>-E</b> </dt> 
<dd>Suppresses output of .ele file.</dd> 
<dt><b>-F</b> </dt> 
<dd>Suppresses output of .face file.</dd> 
<dt><b>-I</b> </dt> 
<dd>Suppresses mesh iteration numbers.</dd> 
<dt><b>-C</b> </dt> 
<dd>Checks the consistency of the final mesh.</dd> 
<dt><b>-Q</b> </dt> 
<dd>Quiet: No terminal output except errors.</dd> 
<dt><b>-V</b> </dt> 
<dd>Verbose: Detailed information on what I'm doing.</dd> 
<dt><b>-v</b> </dt> 
<dd>Prints the version information.</dd> 
<dt><b>-h</b> </dt> 
<dd>Help: A brief instruction for using TetGen.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The wing is described in two files: wing.node and wing.poly. The command line:</p>
<p>tetgen -pq wing</p>
<p>generates the quality mesh in three files: wing.1.node, wing.1.ele, and wing.1.face.</p>

<p>Default, the radius-edge ratio of each tetrahedron is bounded below 2.0. You can impose a tight bound by adding a number directly after the '-q' switch. Like this:</p>
<p>tetgen -pq1.2 wing</p>
<p>generates a quality mesh which have more points inserted than the mesh created in above.</p>

<p>See http://tetgen.berlios.de/switches.examples.html for more examples.</p>
 <h2>SEE ALSO</h2>
<p>netgen (1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ondrej Certik &lt;ondrej@certik.cz&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
