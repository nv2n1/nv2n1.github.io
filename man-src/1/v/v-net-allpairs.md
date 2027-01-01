---
title: "v.net.allpairs(1)"
name: "v-net-allpairs"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-allpairs/"
description: "v.net.allpairs – Computes the shortest path between all pairs of nodes in the network."
---

<p><i></i><b>v.net.allpairs</b> - Computes the shortest path between all pairs of nodes in the network.</p> <h2>KEYWORDS</h2>
<p>vector, network, shortest path</p> <h2>SYNOPSIS</h2>
<p>v.net.allpairs v.net.allpairs --help v.net.allpairs [-g] input=name output=name [arc_layer=string] [node_layer=string] [cats=range] [where=sql_query] [arc_column=name] [arc_backward_column=name] [node_column=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Use geodesic calculation for longitude-latitude projects</dd> 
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
<dt><b>arc_layer</b>=<i>string</i></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>node_layer</b>=<i>string</i></dt> 
<dd>Node layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>arc_column</b>=<i>name</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>name</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>string</i></dt> 
<dd>Node cost column (number)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.allpairs</i> computes the shortest path between each selected node and all other selected nodes. The output is a vector with the selected nodes and the shortest paths.</p> <h2>NOTES</h2>
<p>An attribute table is created and linked to layer <i>arc_layer</i>. The table contains four columns: <i>cat</i>, <i>from_cat</i>, <i>to_cat</i>, <i>cost</i>. Each <i>cat</i> entry denotes the category of the shortest path from the node with category <i>from_cat</i> to the node with category <i>to_cat</i>. If points are specified by <b>cats, layer</b> or <b>where</b> parameters then the table is filled only for the selected points. <br/> If <b>arc_backward_column</b> is not given then then the same costs are used for forward and backward arcs.</p> <h2>EXAMPLE</h2>
<p>Find shortest path along roads from selected archsites (Spearfish sample dataset): <br/>
</p>
<pre># prepare network: connect archsites to roads with threshold 200
v.net input=roads@PERMANENT points=archsites@PERMANENT \
output=roads_net operation=connect thresh=200
# verify result
v.category input=roads_net option=report
# only lines should have a category in layer 1
# only points should have a category in layer 2
# shortest path between all points with categories 1 - 5 in layer 2
v.net.allpairs input=roads_net cats=1-5 out=roads_net_all
v.db.select roads_net_all
</pre>
<p>Result in matrix form: <br/>
</p>
<pre>from\to	1		3		4		5
1	0		18820.386	17206.651	17373.274
3	18820.386	0		1739.079	9040.575
4	17206.651	1739.079	0		7426.84
5	17373.274	9040.575	7426.84		0
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net.path,</i> <i>v.net.distance</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.allpairs source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
