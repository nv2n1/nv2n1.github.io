---
title: "v.to.points(1)"
name: "v-to-points"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-to-points/"
description: "v.to.points – Creates points along input lines in new vector map with 2 layers."
---

<p><i></i><b>v.to.points</b> - Creates points along input lines in new vector map with 2 layers.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, 3D, line, node, vertex, point</p> <h2>SYNOPSIS</h2>
<p>v.to.points v.to.points --help v.to.points [-iprt] input=name [layer=string] [type=string[,string,...]] output=name [use=string] [dmax=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Interpolate points between line vertices (only for use=vertex)</dd> 
<dt><b>-p</b></dt> 
<dd>Use dmax as percentage of line length</dd> 
<dt><b>-r</b></dt> 
<dd>Start from the end node</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute table</dd> 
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
<dd>Line layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face, kernel</i> <br/> Default: <i>point,line,boundary,centroid,face</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>use</b>=<i>string</i></dt> 
<dd>Use line nodes (start/end) or vertices only <br/> Options: <i>node, start, end, vertex</i></dd> 
<dt><b>dmax</b>=<i>float</i></dt> 
<dd>Maximum distance between points in map units or percentage with -p <br/> Default: <i>100</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.to.points</i> creates points along input 2D or 3D lines, boundaries and faces. Point features including centroids and kernels are copied from input vector map to the output. For details see notes about <b>type</b> parameter.</p>
<p>The output is a vector map with 2 layers. Layer 1 holds the category of the input features; all points created along the same line have the same category, equal to the category of that line. In layer 2 each point has its unique category; other attributes stored in layer 2 are <i>lcat</i> - the category of the input line and <i>along</i> - the distance from line’s start.</p>
<p>By default only features with category are processed, see <b>layer</b> parameter for details.</p> <h2>NOTES</h2>
<p>The <b>dmax</b> parameter is the maximum limit but not an exact distance. To place points with exact distance from the beginning of the vector line the user should use <i>v.segment</i>.</p>
<p>Set <b>layer</b> to -1 to process features from all layers including features without category. Features will be assigned new unique categories at layer 1. Option <b>layer=-1</b> should be used to convert boundaries, as in most of cases boundaries lack category values.</p>
<p>The <b>type</b> parameter is used to control which input vector geometry types to convert into points. Some caveats to consider about this parameter:</p> <ul> <li>Points and centroids can be considered as &quot;lines&quot; with only one node. Consequently, the result of selecting <i>point</i> or <i>centroid</i> as the type parameter is that all points/centroids get written into the output vector map. The original category numbers of the input points/centroids get written to the ’<i>lcat</i>’ attribute in layer 2 of the output vector map. All values for <i>along</i> are zero in the output vector map, as only point geometry was used for input (there is no linear distance to calculate <i>along</i>, as each point/centroid is the start <i>and</i> end of its own &quot;line&quot;).</li> <li>Boundaries are treated as lines, with points getting interpolated along the boundary perimeter according to <b>dmax</b>. If two adjoining polygons share a topological boundary, the boundary only gets converted to points once.</li> <li>If the <b>type</b> parameter is set to <i>area</i>, the boundary of each area is converted to points <i>regardless</i> of whether or not there is a topological boundary between adjacent areas. In other words, the common boundary of two adjoining areas, for example, gets converted to points twice. The centroid is not converted to a point in the output vector for <i>type=area</i>.</li>
</ul> <p>The <b>use=vertex</b> option is used to digitize points that fall on the line’s vertices <i>only</i>. Parameter <b>dmax</b> is ignored in this case. Similarly to <b>use=node</b> when only line’s node are used. To filter only starting/ending nodes use <b>use=start/end</b>.</p>
<p>If the <b>-i</b> flag is used in conjunction with the <b>use=vertex</b> option, <i>v.to.points</i> will digitize points on the line vertices, as well as interpolate points between line vertices using <b>dmax</b> as the maximum allowable spacing.</p>
<p>Use the <b>-p</b> flag to treat <b>dmax</b> as a percentage of each line length. For example, to get points created for the beginning, middle and end only, use the <b>-p</b> flag and set <b>dmax</b> so that: <br/>
</p>
<pre> 50 &lt; <i>dmax</i> &lt;= 100
</pre><p>Hence, if <b>dmax</b> is between 0.5x and 1.0x the line length, you will always get points created at exactly the beginning, middle and end of the input line.</p><p>Use the <b>-r</b> flag to create points starting from the end node.</p> <h2>EXAMPLES</h2> <h3>Points along the input lines</h3>
<p>In this example, the ’railroads’ vector lines map of the North Carolina sample dataset is used to create points along the input lines: <br/>
</p>
<pre># The North Carolina data are metric.
# 200m distance for points (maximum limit but not an exact distance)
v.to.points input=railroads output=railroads_points dmax=200
# verify the two layers in the resulting map
v.category input=railroads_points option=report
# vector info
v.info map=railroads_points
</pre> <h3>Extract nodes as points</h3>
<pre>v.to.points input=railroads output=railroads_nodes use=node
</pre> <h3>Extract starting/ending nodes as points</h3>
<pre>v.to.points input=railroads output=railroads_start use=start
v.to.points input=railroads output=railroads_end use=end
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.segment,</i> <i>v.split,</i> <i>v.to.rast,</i> <i>v.to.db</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek <br/> Updated to GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.to.points source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
