---
title: "v.net(1)"
name: "v-net"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net/"
description: "v.net – Performs network maintenance."
---

<p><i></i><b>v.net</b> - Performs network maintenance.</p> <h2>KEYWORDS</h2>
<p>vector, network, network maintenance</p> <h2>SYNOPSIS</h2>
<p>v.net v.net --help v.net [-cs] [input=name] [points=name] [output=name] operation=string [arc_layer=string] [arc_type=string[,string,...]] [node_layer=string] [threshold=float] [file=name] [turn_layer=string] [turn_cat_layer=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Assign unique categories to new points <br/> For operation ’nodes’</dd> 
<dt><b>-s</b></dt> 
<dd>Snap points to network <br/> For operation ’connect’. By default, a new line from the point to the network is created.</dd> 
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
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of input vector line map (arcs) <br/> Required for operation ’nodes’, ’connect’, ’report’ and ’nreport’</dd> 
<dt><b>points</b>=<i>name</i></dt> 
<dd>Name of input vector point map (nodes) <br/> Required for operation ’connect’ and ’arcs’</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map</dd> 
<dt><b>operation</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Operation to be performed <br/> Options: <i>nodes, connect, arcs, report, nreport, turntable</i> <br/> <b>nodes</b>: new point is placed on each node (line end) if doesn’t exist <br/> <b>connect</b>: connect still unconnected points to vector network by inserting new line(s) <br/> <b>arcs</b>: new line is created from start point to end point <br/> <b>report</b>: print to standard output {line_category start_point_category end_point_category} <br/> <b>nreport</b>: print to standard output {point_category line_category[,line_category...]} <br/> <b>turntable</b>: create turntable on vector network</dd> 
<dt><b>arc_layer</b>=<i>string</i></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>arc_type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Arc type <br/> Input feature type <br/> Options: <i>line, boundary</i> <br/> Default: <i>line,boundary</i></dd> 
<dt><b>node_layer</b>=<i>string</i></dt> 
<dd>Node layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>threshold</b>=<i>float</i></dt> 
<dd>Threshold <br/> Required for operation ’connect’. Connect points in given threshold.</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Name of input file <br/> Required for operation ’arcs’ (’-’ for standard input)</dd> 
<dt><b>turn_layer</b>=<i>string</i></dt> 
<dd>Turntable layer <br/> Layer where turntable will be attached. Format: layer number[/layer name].Required for operation ’turntable’. <br/> Default: <i>3</i></dd> 
<dt><b>turn_cat_layer</b>=<i>string</i></dt> 
<dd>Layer with unique categories used in turntable <br/> Layer with unique categories for every line in arc_layer and point on every node. The categories are used in turntable. Format: layer number[/layer name]. Required for operation ’turntable’. <br/> Default: <i>4</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net</i> is used for network preparation and maintenance. Its main use is to create a vector network from vector lines (<i>arcs</i> <i></i>) and points (<i>nodes</i>) by creating nodes from intersections in a map of vector lines (<i>node</i> operator), by connecting a vector lines map with a points map (<i>connect</i> operator), and by creating new lines between pairs of vector points (<i>arcs</i> operator).</p>
<p>A GIS network consists of topologically correct lines (arcs). That is, the lines must be connected by shared vertices where real connections exist. In GRASS you also can add nodes to the network. These are specially designated vertices used for analyzing network properties or computing cost/distance measures. That is, <b>not all vertices are treated as nodes by</b> <b>default</b>. Only <i>v.net.path</i> can use a network without nodes, they are required for all the other network modules. In GRASS, network arcs are stored in one data layer (normally layer 1) and nodes are stored in a different data layer (normally layer 2).</p>
<p><i>v.net</i> offers two ways to add nodes to a network of arcs and one method to add arcs to a set of nodes:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Use the <i>connect</i> operation to create nodes from a vector points file and add these nodes to an existing vector network of arcs (i.e., lines/boundaries). This is useful when the goal is to analyze a set of places (points) in relation to a network--for example travel costs between places. Only points within the <i>thresh</i> (threshold) distance to a line/boundary will be connected as network nodes. There are two ways to connect nodes. By default, <i>v.net</i> will create new lines connecting each point to the closest line of the network. If you use the <i>-s</i> flag, however, the new nodes will be added on the closest line of the network at the point closest to the point you wish to add. When using the <i>connect</i> operation, some lines will share the same category. In order to assign unique costs to each line, a new layer needs to be created with <br/> v.category input=yourmap option=add cat=1 step=1 layer=3 output=newmap <br/> followed by <br/> v.db.addtable map=newmap layer=3 table=tablename.</dd> 
<dt><b>2</b></dt> 
<dd>Create nodes and arcs from a vector line/boundary file using the <i>node</i> operation. This is useful if you are mostly interested in the network itself and thus you can use intersections of the network as start and end points. Nodes will be created at all intersections of two or more lines. For an <i>arc</i> that consists of several segments connected by vertices (the typical case), only the starting and ending vertices are treated as network nodes.</dd> 
<dt><b>3</b></dt> 
<dd>Create straight-line arcs between pairs of nodes with the <i>arcs</i> option. This produces networks like those of airline flights between airports. It is also similar to the kind of network created with social networking software, making it possible to create georeferenced social networks.</dd>
</dl>
<p>While the arcs created with v.net will retain any attribute information associated with the input vector line/boundary file in data layer 1, nodes created and stored in data layer 2 will not have any associated attribute information.</p>
<p>For nodes created using the <i>connect</i> and <i>arcs</i> operations (methods 1 and 3 above), the nodes can be reconnected to the attribute table of the input vector points file using the attribute table manager (&quot;manage layers&quot; tab) or by running <i>v.db.connect</i>.</p>
<p>For nodes created using the <i>nodes</i> operation (method 2 above), it is possible to create an attribute table for the new nodes in layer 2 using the attribute table manager and connect it to layer 2 (&quot;manage layers&quot; tab) or to create a table with <i>v.db.addtable</i>, connect it to layer 2 with <i>v.db.connect</i>, and update the new table with cat values with <i>v.to.db</i>.</p>
<p>The <i>turntable</i> operation creates a turntable with the costs for every possible turn on every possible node (intersection, crossroad) in given layer (arc_layer). U-turns are taken in account too. Turntable is created in <b>turn_layer</b> and <b>turn_cat_layer</b>. Building the turntable allows you to model e.g. traffic code, where some turns may be prohibited. If features in analyzed network are changed, the turntable must be created again (e.g. it includes v.net connect operation). Turntable name consists of output vector map name + &quot;_turntable_&quot; + &quot;t&quot; + &quot;_&quot; + turn_layer + &quot;_&quot; + &quot;tuc&quot; + &quot;_&quot; + turn_cat_layer + &quot;_&quot; + &quot;a&quot; + &quot;_&quot; + arc_layer e. g. roads_turntable_t_3_tuc_4_a_1</p>
<p>These modules are able to work with the turntable: <i></i> <i>v.net.alloc,</i> <i>v.net.iso,</i> <i>v.net.path,</i> <i>v.net.salesman</i> <i></i> For more information about turns in the vector network analyses see the &quot;turns&quot; wiki page.</p>
<p>Once a vector network has been created, it can be analyzed in a number of powerful ways using the suite of <i>v.net</i>.* modules. The shortest route between two nodes, following arcs, can be computed (<i>v.net.path</i>), as can the shortest route that will pass through a set of nodes and return to the starting node (<i>v.net.salesman</i>). Least cost routes through the network can be calculated on the basis of distance only or on the basis of distance weighted by an attribute associated with each arc (for example, travel speed along a network segment). A network can be divided into concentric zones of equal travel cost around one or more nodes (<i>v.net.iso</i>) or subdivided so that each node is surrounded by a zone in which all arcs can be reached with the same travel costs as all arcs surrounding each other node (<i>v.net.alloc</i>). In addition to the modules listed above, the GRASS vector networking suite includes numerous other modules for analysis of network costs and connectivity. These include: <i></i> <i>v.net.allpairs,</i> <i>v.net.bridge,</i> <i>v.net.centrality,</i> <i>v.net.components,</i> <i>v.net.distance,</i> <i>v.net.flow,</i> <i>v.net.spanningtree,</i> <i>v.net.steiner,</i> <i>v.net.timetable,</i> <i>v.net.visibility</i> <i></i></p> <h2>NOTES</h2>
<p>For a vector map prepared for network analysis in GRASS, nodes are represented by the grass-internal geometry type <i>node</i> and arcs by the geometry type <i>line</i>. If vector editing is required to modify the graph, <i>g.gui.vdigit</i> or <i>v.edit</i> can be used. See also the Linear Referencing System available in GRASS.</p> <h2>EXAMPLES</h2>
<p>The examples are North Carolina dataset based.</p> <h3>Create nodes globally for all line ends and intersections</h3>
<pre>v.net input=streets_wake output=streets_node operation=nodes
# verify result
v.category streets_node option=report
</pre> <h3>Merge in nodes from a separate map within given threshold</h3>
<pre>v.net input=streets_wake points=firestations out=streets_net \
      operation=connect threshold=500
# verify result
v.category streets_net option=report
</pre>
<p>The nodes are stored in layer 2 unless node_layer=1 is used.</p> <h3>Generating network for vector point map</h3>
<p>For generating network for given vector point map an input file in the following format is required: <br/>
</p>
<pre>[category of edge] [category of start node] [category of end node]
</pre>
<p>Option 1: Save the file (e.g. &quot;points.txt&quot;) and generate the map: <br/>
</p>
<pre>v.net points=geodetic_swwake_pts output=geodetic_swwake_pts_net \
      operation=arcs file=points.txt
# verify result
v.category geodetic_swwake_pts_net option=report
</pre>
<p>Option 2: Read in from command line: <br/>
</p>
<pre>v.net points=geodetic_swwake_pts output=geodetic_swwake_pts_net \
      operation=arcs file=- &lt;&lt; EOF
1 28000 28005
2 27945 27958
3 27886 27897
EOF
# verify result
v.category geodetic_swwake_pts_net option=report
</pre> <h3>Generating network with turntable for vector point map</h3>
<p>Following example generates a vector map with turntable: <br/>
</p>
<pre>v.net operation=turntable in=railroads out=railroads_ttb
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.gui.vdigit,</i> <i>v.edit,</i> <i>Vector Network Analysis Tool</i> <i></i></p>
<p><i></i> <i>v.net.alloc,</i> <i>v.net.allpairs,</i> <i>v.net.bridge,</i> <i>v.net.centrality,</i> <i>v.net.components,</i> <i>v.net.connectivity,</i> <i>v.net.distance,</i> <i>v.net.flow,</i> <i>v.net.iso,</i> <i>v.net.path,</i> <i>v.net.salesman,</i> <i>v.net.spanningtree,</i> <i>v.net.steiner,</i> <i>v.net.timetable,</i> <i>v.net.visibility</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-irst, Trento, Italy <br/> Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy and CTU in Prague, Czech Republic (operation ’connect’ and ’arcs’) <br/> Markus Metz: important fixes and improvements</p> <h3>TURNS SUPPORT</h3>
<p>The turns support was implemnented as part of GRASS GIS turns cost project at Czech Technical University in Prague, Czech Republic. Eliska Kyzlikova, Stepan Turek, Lukas Bocan and Viera Bejdova participated at the project. Implementation: Stepan Turek Documentation: Lukas Bocan Mentor: Martin Landa</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net source code (history)</p>
<p>Latest change: Thursday Oct 02 17:25:23 2025 in commit: 52c8278fcfb1568f2dcab64c4657c305cc5f0aa1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
