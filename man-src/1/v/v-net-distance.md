---
title: "v.net.distance(1)"
name: "v-net-distance"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-distance/"
description: "v.net.distance – Computes shortest distance via the network between the given sets of features. Finds the shortest paths from each ’from’ point to the nearest ’to’ feature and various information about this relation..."
---

<p><i></i><b>v.net.distance</b> - Computes shortest distance via the network between the given sets of features. <br/> Finds the shortest paths from each ’from’ point to the nearest ’to’ feature and various information about this relation are uploaded to the attribute table.</p> <h2>KEYWORDS</h2>
<p>vector, network, shortest path</p> <h2>SYNOPSIS</h2>
<p>v.net.distance v.net.distance --help v.net.distance [-gl] input=name output=name [arc_layer=string] [arc_type=string[,string,...]] [node_layer=string] [from_layer=string] [from_cats=range] [from_where=sql_query] [to_layer=string] [to_type=string[,string,...]] [to_cats=range] [to_where=sql_query] [arc_column=name] [arc_backward_column=name] [node_column=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Use geodesic calculation for longitude-latitude projects</dd> 
<dt><b>-l</b></dt> 
<dd>Write each output path as one line, not as original input segments.</dd> 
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
<dt><b>arc_type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Arc type <br/> Input feature type <br/> Options: <i>line, boundary</i> <br/> Default: <i>line,boundary</i></dd> 
<dt><b>node_layer</b>=<i>string</i></dt> 
<dd>Node layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>from_layer</b>=<i>string</i></dt> 
<dd>From layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>from_cats</b>=<i>range</i></dt> 
<dd>From category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>from_where</b>=<i>sql_query</i></dt> 
<dd>From WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>to_layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> To layer number or name <br/> Default: <i>1</i></dd> 
<dt><b>to_type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>To feature type <br/> Options: <i>point, line, boundary</i> <br/> Default: <i>point</i></dd> 
<dt><b>to_cats</b>=<i>range</i></dt> 
<dd>To category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>to_where</b>=<i>sql_query</i></dt> 
<dd>To WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>arc_column</b>=<i>name</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>name</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>name</i></dt> 
<dd>Node cost column (number)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.distance</i> finds the nearest element in set <i>to</i> for every point in set <i>from</i>.</p> <h2>NOTES</h2>
<p>These two sets are given by the respective <b>layer</b>, <b>where</b> and <b>cats</b> parameters. The type of <i>to</i> features is specified by <b>to_type</b> parameter. All <i>from</i> features are <i>points</i>. A table is linked to <b>output</b> map containing various information about the relation. More specifically, the table has three columns: <i>cat</i>, <i>tcat</i> and <i>dist</i> storing category of each <i>from</i> feature, category of the nearest <i>to</i> feature and the distance between them respectively.</p>
<p>Furthermore, the <b>output</b> map contains the shortest path between each <i>cat</i>, <i>tcat</i> pair. Each path consists of several lines. If a line is on the shortest path from a point then the category of this point is assigned to the line. Note that every line may contain more than one category value since a single line may be on the shortest path for more than one <i>from</i> feature. And so the shortest paths can be easily obtained by querying lines with corresponding category number. Alternatively, unique paths can be created with the <i>-l</i> flag where each path will be a separate single line in the output.</p>
<p>The costs of arcs in forward and backward direction are specified by <b>arc_column</b> and <b>arc_backward_column</b> columns respectively. If <b>arc_backward_column</b> is not given, the same cost is used in both directions.</p>
<p><i>v.net.distance</i> will not work if you are trying to find the nearest neighbors within a group of nodes, i.e. where <i>to</i> and <i>from</i> are the same set of nodes, as the closest node will be the node itself and the result will be zero-length paths. In order to find nearest neighbors within a group of nodes, you can either loop through each node as <i>to</i> and all other nodes as <i>from</i> or create a complete distance matrix with v.net.allpairs and select the lowest non-zero distance for each node.</p> <h2>EXAMPLES</h2> <h3>Shortest path and distance between school and nearest hospital</h3>
<p>Find shortest path and distance from every school to the nearest hospital and show all paths.</p>
<p>Streets are grey lines, schools are green circles, hospitals are red crosses, shortest paths are blue lines:</p>

<pre># connect schools to streets as layer 2
v.net input=streets_wake points=schools_wake output=streets_net1 \
      operation=connect thresh=400 arc_layer=1 node_layer=2
# connect hospitals to streets as layer 3
v.net input=streets_net1 points=hospitals output=streets_net2 \
      operation=connect thresh=400 arc_layer=1 node_layer=3
# inspect the result
v.category in=streets_net2 op=report
# shortest paths from schools (points in layer 2) to nearest hospitals (points in layer 3)
v.net.distance in=streets_net2 out=schools_to_hospitals flayer=2 to_layer=3
# visualization
g.region vector=streets_wake
d.mon wx0
d.vect streets_wake color=220:220:220
d.vect schools_wake color=green size=10
d.vect map=hospitals icon=basic/cross3 size=15 color=black fcolor=red
d.vect schools_to_hospitals
</pre> <h3>Distance between point source of pollution and sample points along streams</h3>
<p>Example with streams of the NC sample data set.</p>

<pre># add coordinates of pollution point source of pollution as vector
pollution.txt:
634731.563206905|216390.501834892
v.in.ascii input=pollution.txt output=pollution
# add table to vector
v.db.addtable map=pollution
# add coordinates of sample points as vector
samples.txt:
634813.332814905|216333.590706166
634893.462007813|216273.763350851
634918.660011082|216254.949609689
v.in.ascii input=samples.txt output=samples
# add table to vector
v.db.addtable map=samples
# connect samples and pollution to streams
v.net -c input=streams points=samples output=streams_samples \
         operation=connect node_layer=3 threshold=10 \
v.net -c input=streams_samples points=pollution
         output=streams_samples_pollution operation=connect \
         node_layer=4 threshold=10
# check vector layers
v.category input=streams_samples_pollution option=report
Layer/table: 1/streams_samples_pollution
type       count        min        max
point          0          0          0
line        8562      40102     101351
boundary       0          0          0
centroid       0          0          0
area           0          0          0
face           0          0          0
kernel         0          0          0
all         8562      40102     101351
Layer: 3
type       count        min        max
point          3          1          3
line           0          0          0
boundary       0          0          0
centroid       0          0          0
area           0          0          0
face           0          0          0
kernel         0          0          0
all            3          1          3
Layer: 4
type       count        min        max
point          1          1          1
line           0          0          0
boundary       0          0          0
centroid       0          0          0
area           0          0          0
face           0          0          0
kernel         0          0          0
all            1          1          1
# calculate distance between sample points and pollution point source
v.net.distance input=streams_samples_pollution \
      output=distance_samples_to_pollution from_layer=3 to_layer=4
# check results
v.report map=distance_samples_to_pollution@vnettest option=length
cat|tcat|dist|length
1|1|100.0|100.0
2|1|200.0|200.0
3|1|231.446|231.446
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net.path,</i> <i>v.net.allpairs,</i> <i>v.net.distance,</i> <i>v.net.alloc</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.distance source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
