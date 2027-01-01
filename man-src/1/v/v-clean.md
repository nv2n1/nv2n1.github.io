---
title: "v.clean(1)"
name: "v-clean"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-clean/"
description: "v.clean – Toolset for cleaning topology of vector map."
---

<p><i></i><b>v.clean</b> - Toolset for cleaning topology of vector map.</p> <h2>KEYWORDS</h2>
<p>vector, topology, geometry, snapping</p> <h2>SYNOPSIS</h2>
<p>v.clean v.clean --help v.clean [-bc] input=name [layer=string] [type=string[,string,...]] output=name [error=name] tool=string[,string,...] [threshold=float[,float,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-b</b></dt> 
<dd>Do not build topology for the output vector</dd> 
<dt><b>-c</b></dt> 
<dd>Combine tools with recommended follow-up tools</dd> 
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
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face, kernel</i> <br/> Default: <i>point,line,boundary,centroid,area,face,kernel</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>error</b>=<i>name</i></dt> 
<dd>Name of output map where errors are written</dd> 
<dt><b>tool</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Cleaning tool <br/> Options: <i>break, snap, rmdangle, chdangle, rmbridge, chbridge, rmdupl, rmdac, bpol, prune, rmarea, rmline, rmsa</i> <br/> <b>break</b>: break lines at each intersection <br/> <b>snap</b>: snap lines to vertex in threshold <br/> <b>rmdangle</b>: remove dangles, threshold ignored if &lt; 0 <br/> <b>chdangle</b>: change the type of boundary dangle to line, threshold ignored if &lt; 0, input line type is ignored <br/> <b>rmbridge</b>: remove bridges connecting area and island or 2 islands <br/> <b>chbridge</b>: change the type of bridges connecting area and island or 2 islands from boundary to line <br/> <b>rmdupl</b>: remove duplicate geometry features (pay attention to categories!) <br/> <b>rmdac</b>: remove duplicate area centroids (’type’ option ignored) <br/> <b>bpol</b>: break (topologically clean) polygons (imported from non topological format, like ShapeFile). Boundaries are broken on each point shared between 2 and more polygons where angles of segments are different <br/> <b>prune</b>: remove vertices in threshold from lines and boundaries, boundary is pruned only if topology is not damaged (new intersection, changed attachment of centroid), first and last segment of the boundary is never changed <br/> <b>rmarea</b>: remove small areas, the longest boundary with adjacent area is removed <br/> <b>rmline</b>: remove all lines or boundaries of zero length, threshold is ignored <br/> <b>rmsa</b>: remove small angles between lines at nodes</dd> 
<dt><b>threshold</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>One value for each tool; for threshold units, see each tool <br/> Default: 0.0[,0.0,...])</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.clean</i> allows the user to automatically fix topology of vector maps. Several tools may be listed to be executed sequentially. In this case, also the threshold parameter requires several values to be listed accordingly. An error map is optionally written which stores the erroneous geometries.</p> <h3>Break lines/boundaries</h3>
<p><i>tool=break</i></p>
<p>The <i>break</i> tool breaks lines/boundaries at intersections and it also breaks lines/boundaries forming a collapsed loop. For example, 0.0;1.0;0.0 is broken at 1.0.</p>
<p>Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if <i>v.clean</i> is run with several tools.</p>
<p>Hint: Breaking lines should be followed by removing duplicates, e.g. <i>v.clean ... tool=break,rmdupl</i>. If the <i>-c</i> flag is used with <i>v.clean ... tool=break</i>, duplicates are automatically removed.</p> <h3>Remove duplicate geometry features</h3>
<p><i>tool=rmdupl</i></p>
<p>The <i>rmdupl</i> tool removes geometry features with identical coordinates. Categories are merged. If a point and a centroid have identical coordinates, one of them will be removed if both points and centroids are selected with <i>v.clean ... type=point,centroid</i>. The same applies for lines and boundaries.</p>
<p>Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if <i>v.clean</i> is run with several tools.</p>
<p>The <i>rmdupl</i> tool should be used after breaking lines and breaking polygons.</p> <h3>Remove dangles or change boundary dangles to type line</h3>
<p><i>tool=rmdangle</i> and <i>tool=chdangle</i></p>
<p>A line/boundary is considered to be a dangle if no other line of given <i>type</i> is on at least one end node. If a dangle is formed by several lines, such a string of lines is taken as one dangle and line lengths are summarized. The <i>rmdangle</i> tool deletes a dangle if the (combined) length is shorter than <i>thresh</i> or <i>thresh</i> &lt; 0. If the combined length is larger than <i>thresh</i>, nothing is deleted.</p>
<p>Threshold has to be given as maximum line/boundary length in map units; for latitude-longitude projects in degrees. Dangles shorter than <i>thresh</i> are removed sequentially. All dangles will be removed if <i>thresh</i> &lt; 0.</p>
<p>With <i>thresh</i> &lt; 0, only closed loops and lines connecting loops will remain. This is useful to remove all incorrect boundaries after other cleaning operations with <i>thres</i> is &lt; 0. Areas can then be successfully built.</p>
<p>To preferentially remove shortest dangles first, a first pass with a small <i>thresh</i> value can be followed by subsequent passes with higher <i>thresh</i> values. This can be done as one <i>v.clean</i> job by listing the tool several times and by defining a list of increasing <i>thresh</i> values.</p>
<p>The <i>chdangle</i> tool is similar to the <i>rmdangle</i> tool, but works only on boundaries and changes dangling boundaries to lines instead of removing them.</p> <h3>Remove or change bridges connecting an area and an island or two islands</h3>
<p><i>tool=rmbridge</i> and <i>tool=chbridge</i></p>
<p>A bridge is an area type connection of an island (polygon in a polygon) to the outer polygon. This is topologically incorrect (but OGC Simple Features allow it). The <i>rmbridge</i> tool removes bridges and the <i>chbridge</i> tool changes bridges to type line: <br/>
</p>
<pre>    +-------------+             +-------------+   +-------------+
    |            P|  P: polygon |            P|   |            P|
    |    +---+    |  I: island  |    +---+    |   |    +---+    |
    |    | I |    |  B: bridge  |    | I |    |   |    | I |    |
    |    |   |    |  L: line    |    |   |    |   |    |   |    |
    |    +-+-+    |             |    +---+    |   |    +-.-+    |
    |      |      |             |             |   |      .      |
    |      | B    |             |             |   |      . L    |
    |      |      |             |             |   |      .      |
    +------+------+             +-------------+   +-------------+
</pre>
<p>Islands and areas must be already clean, i.e. without dangles or small angles, e.g. <i>v.clean ... type=boundary tool=rmdangle,rmsa,break,rmdupl,rmbridge</i> <i>thresh=-1,0,0,0,0</i>.</p>
<p>Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if <i>v.clean</i> is run with several tools.</p> <h3>Snap lines to vertex in threshold</h3>
<p><i>tool=snap</i></p>
<p>The <i>snap</i> tool snaps vertices to another vertex not farther away than <i>thresh</i>. If there is no other vertex within <i>thresh</i>, no snapping will be done. The <i>type</i> option can have a strong influence on the result. A too large threshold and <i>type=boundary</i> can severely damage area topology, beyond repair.</p>
<p>Threshold gives maximum distance to another vertex in map units, for latitude-longitude projects in degrees.</p>
<p>Snapped boundaries may need to be cleaned with <i>break,rmdupl,rmsa</i>. If the <i>-c</i> flag is used with <i>v.clean tool=snap</i>, the sequence of <i>break,rmdupl,rmsa</i> is automatically repeated after snapping until no more small angles a left. Additional cleaning with e.g. <i>tool=rmdangle</i>may be necessary.</p> <h3>Remove duplicate area centroids</h3>
<p><i>tool=rmdac</i></p>
<p>The <i>rmdac</i> tool removes duplicate area centroids that can result from deleting boundaries.</p>
<p>Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if <i>v.clean</i> is run with several tools.</p> <h3>Break (topologically clean) areas (imported from a non topological</h3>
<p>format like ShapeFile) <i>tool=bpol</i></p>
<p>The <i>bpol</i> tool breaks boundaries on each point shared between 2 and more areas where angles of boundary segments are different and on all boundary nodes (start and end points of each boundary). The <i>bpol</i> tool behaves similar to <i>break</i> for boundaries, but does not break collapsed loops. The <i>bpol</i> tool is faster than the <i>break</i> tool but needs more memory.</p>
<p>Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if <i>v.clean</i> is run with several tools.</p>
<p>The <i>bpol</i> tool should be followed by <i>rmdupl</i>. If the <i>-c</i> flag is used with <i>v.clean ... tool=bpol</i>, duplicates are automatically removed.</p> <h3>Remove vertices in threshold from lines and boundaries</h3>
<p><i>tool=prune</i></p>
<p>The <i>prune</i> tool simplifies lines and boundaries by removing vertices according to threshold. This tool preserves area topology, areas are never deleted and centroid attachment is never changed. <i>v.generalize</i> offers much more functionality for line simplification but does not preserve area topology.</p> <h3>Remove small areas</h3>
<p><i>tool=rmarea</i></p>
<p>The <i>rmarea</i> tool removes all areas &lt;= <i>thresh</i>. The longest boundary with an adjacent area is removed or all boundaries if there is no adjacent area. Area categories are not combined when a small area is merged with a larger area.</p>
<p>Threshold must always be in square meters, also for latitude-longitude projects or projects with units other than meters.</p> <h3>Remove all lines or boundaries of zero length</h3>
<p><i>tool=rmline</i></p>
<p>The <i>rmline</i> tool removes all lines or boundaries of zero length that may have resulted from other cleaning operations. Zero length boundaries are redundant and do not influence area topology.</p>
<p>Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if <i>v.clean</i> is run with several tools.</p> <h3>Remove small angles between lines at nodes</h3>
<p><i>tool=rmsa</i></p>
<p>The <i>rmsa</i> tool only concerns angles which are so small that the calculated angle is 0. The following figure should help demonstrate what the tool does.</p>
<p>Threshold does not apply, use dummy value if <i>v.clean</i> is run with several tools.</p>

<table> <tr> <td></td> </tr> <tr> <td><i>tool=rmsa</i></td> </tr>
</table>
<p>The <i>rmsa</i> tool should be followed by <i>break,rmdupl</i>. The <i>rmsa</i> tool followed by <i>break,rmdupl</i> may need to be run more than once to remove all small angles. If the <i>-c</i> flag is used with <i>v.clean ... tool=rmsa</i>, the sequence of <i>rmsa,break,rmdupl</i> is automatically repeated until no more small angles a left.</p> <h2>NOTES</h2>
<p>The user does <b>not</b> have to run <i>v.build</i> on the <i>output</i> vector, unless the <i>-b</i> flag was used. The <i>-b</i> flag affects <b>only</b> the <i>output</i> vector - topology is always built for <i>error</i> vector.</p> <h2>EXAMPLES</h2> <h3>Snap lines to vertex in threshold</h3>
<pre>v.clean input=testmap output=cleanmap tool=snap threshold=1
</pre> <h3>Inspecting the topological errors visually</h3>
<p>Both <i>v.build</i> and <i>v.clean</i> can collect the topological errors into a vector map: <br/>
</p>
<pre>v.build -e map=imported error=build_errors
v.clean -c input=imported output=clean error=cleaning_errors tool=snap,rmdangle,rmbridge,chbridge,bpol,prune threshold=5
</pre>
<p>The vector maps can be visualized together with the original data by the following set of display commands: <br/>
</p>
<pre>d.vect map=imported color=26:26:26 fill_color=77:77:77 width=5
d.vect map=build_errors color=255:33:36 fill_color=none width=5 icon=basic/point size=30
d.vect map=cleaning_errors color=255:33:36 fill_color=none width=5 icon=basic/point size=30
</pre><p><i>Figure: Topological errors detected in the original data (left)</i> <i>and cleaned data (right)</i></p> <h3>Cleaning OGR imported data (Simple Feature data) such as SHAPE file</h3>
<p>The import of areas with <i>v.in.ogr -c</i> (no cleaning) requires a subsequent run of <i>v.clean</i> to update the map to a topologically valid structure (removal of duplicate collinear lines etc). The tools used for that are <i>bpol</i> and <i>rmdupl</i>: <br/>
</p>
<pre>v.clean input=areamap output=areamap_clean tool=bpol,rmdupl type=boundary
</pre> <h3>Extracting intersection points of vector lines</h3>
<pre>v.clean input=lines1 output=lines2 err=points tool=break type=line
</pre>
<p>Intersection points are written to ’points’ map.</p> <h3>Break lines</h3>
<p><i>v.clean</i> will break the lines where they cross, creating new node if needed. Example: <br/>
</p>
<pre>v.in.ascii -n out=crossed_lines format=standard &lt;&lt; EOF
L 2
 0 5
 10 5
L 2
 5 0
 5 10
EOF
v.clean in=crossed_lines out=crossed_lines_brk \
        error=intersection tool=break type=line
</pre> <h3>Remove all lines of zero length</h3>
<pre>v.out.ascii zero format=standard
L  2 1
 -819832.09065589 -987825.2187231
 -806227.28362601 -971104.80702988
 1     1
L  2 1
 -799165.24638913 -972974.16982788
 -799165.24638913 -972974.16982788
 1     2
v.clean input=zero output=zero_clean tool=rmline type=line
v.out.ascii zero_clean format=standard
L  2 1
 -819832.09065589 -987825.2187231
 -806227.28362601 -971104.80702988
 1     1
</pre>
<p>v.clean type=boundary would remove nothing.</p> <h3>Repeatedly remove dangling lines up to 50m length</h3>
<pre>v.clean input=testmap output=cleanmap type=line \
        tool=rmdangle,rmdangle,rmdangle,rmdangle threshold=5,10,20,50
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.info,</i> <i>v.build,</i> <i>g.gui.vdigit,</i> <i>v.edit,</i> <i>v.fill.holes,</i> <i>v.generalize</i> <i></i></p> <h2>AUTHORS</h2>
<p>David Gerdes, U.S. Army Construction Engineering Research Laboratory <br/> Radim Blazek, ITC-irst, Trento, Italy <br/> Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.clean source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
