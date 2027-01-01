---
title: "v.net.path(1)"
name: "v-net-path"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-path/"
description: "v.net.path – Finds shortest path on vector network."
---

<p><i></i><b>v.net.path</b> - Finds shortest path on vector network.</p> <h2>KEYWORDS</h2>
<p>vector, network, shortest path</p> <h2>SYNOPSIS</h2>
<p>v.net.path v.net.path --help v.net.path [-tgs] input=name output=name arc_layer=string arc_type=string[,string,...] node_layer=string [file=name] [arc_column=string] [arc_backward_column=string] [node_column=string] [dmax=float] [turn_layer=string] [turn_cat_layer=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Use turntable</dd> 
<dt><b>-g</b></dt> 
<dd>Use geodesic calculation for longitude-latitude projects</dd> 
<dt><b>-s</b></dt> 
<dd>Write output as original input segments, not each path as one line.</dd> 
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
<dt><b>arc_layer</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>arc_type</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Arc type <br/> Input feature type <br/> Options: <i>line, boundary</i> <br/> Default: <i>line,boundary</i></dd> 
<dt><b>node_layer</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Node layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Name of file containing start and end points. If not given, read from stdin</dd> 
<dt><b>arc_column</b>=<i>string</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>string</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>string</i></dt> 
<dd>Node cost column (number)</dd> 
<dt><b>dmax</b>=<i>float</i></dt> 
<dd>Maximum distance to the network <br/> If start/end are given as coordinates. If start/end point is outside this threshold, the path is not found and error message is printed. To speed up the process, keep this value as low as possible. <br/> Default: <i>1000</i></dd> 
<dt><b>turn_layer</b>=<i>string</i></dt> 
<dd>Layer with turntable <br/> Relevant only with -t flag <br/> Default: <i>3</i></dd> 
<dt><b>turn_cat_layer</b>=<i>string</i></dt> 
<dd>Layer with unique categories used in turntable <br/> Relevant only with -t flag <br/> Default: <i>4</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.path</i> determines least costly, e.g. shortest or fastest path(s) on a vector network.</p>
<p>Costs may be either line lengths, or attributes saved in a database table. These attribute values are taken as costs of whole segments, not as costs to traverse a length unit (e.g. meter) of the segment. For example, if the speed limit is 100 km / h, the cost to traverse a 10 km long road segment must be calculated as <br/>
</p>
<pre>length / speed = 10 km / (100 km/h) = 0.1 h.
</pre><p>Supported are cost assignments for both arcs and nodes, and also different costs for both directions of a vector line. For areas, costs will be calculated along boundary lines.</p><p>The input vector needs to be prepared with v.net operation=connect in order to connect points representing center nodes to the network.</p>
<p>Nodes and arcs can be closed using cost = -1.</p>
<p>Least cost paths are written to the output vector map with an attached attribute table.</p>
<p>Nodes can be</p> <ul> <li>piped into the program from file or from stdin, or</li> <li>defined in the graphical user interface (&quot;enter values interactively&quot;).</li>
</ul><p>The syntax is as follows:
</p><pre>id start_point_category end_point_category
</pre><p>(Example: 1 1 2)</p><p>or <br/>
</p>
<pre>id start_point_x start_point_y end_point_x end_point_y
</pre>
<p>Points specified by category must be exactly on network nodes, and the input vector map needs to be prepared with v.net operation=connect.</p>
<p>When specifying coordinates, the next network node to a given coordinate pair is used.</p>
<p>The attribute table will contain the following attributes:</p> <ul> <li>cat - path unique category assigned by module</li> <li>id - path id (read from input)</li> <li>fcat - from point category</li> <li>tcat - to point category</li> <li>sp - result status:</li>
</ul> <ul> <li>0 - OK, path found</li> <li>1 - node is not reachable</li> <li>2 - point of given category does not exist</li>
</ul> <ul> <li>cost - travelling costs (on the network, not to/from network)</li> <li>fdist - the distance from first point to the network</li> <li>tdist - the distance from the network to second point</li>
</ul> <p>Application of flag <b>-t</b> enables a turntable support. This flag requires additional parameters <b>turn_layer</b> and <b>turn_cat_layer</b> that are otherwise ignored. The turntable allows to model e.g. traffic code, where some turns may be prohibited. This means that the input layer is expanded by turntable with costs of every possible turn on any possible node (intersection) in both directions. Turntable can be created by the <i>v.net</i> module. For more information about turns in the vector network analyses see wiki page.</p> <h2>NOTES</h2>
<p>Nodes and arcs can be closed using cost = -1.</p>
<p>If the cost columns <b>arc_column</b>, <b>arc_backward_column</b> and <b>node_column</b> are not specified, the length of network segments is measured and zero costs are assumed for nodes.</p>
<p>When using attributes, the length of segments is not used. To get accurate results, the line length must be taken into account when assigning costs as attributes. For example, to get the <i>fastest path</i>, the columns ’max_speed’ and ’length’ are required. The correct fastest path can then be found by specifying arc_column=length/max_speed. If not yet existing, the column containing the line length (&quot;length&quot;) has to added to the attributes table using <i>v.to.db</i>.</p> <h2>EXAMPLE</h2>
<p>Shortest (red) and fastest (blue) path between two digitized nodes (Spearfish):</p>

<pre># Spearfish
echo &quot;1|601955.1|4916944.9|start
2|594385.6|4921565.2|end&quot; | v.in.ascii in=- cat=1 x=2 y=3 out=startend col=&quot;cat integer, \
                         east double precision, north double precision, label varchar(6)&quot;
v.db.select startend
g.copy vect=roads,myroads
# create lines map connecting points to network
v.net myroads points=startend out=myroads_net op=connect thresh=500 arc_layer=1 node_layer=2
# set up costs
# create unique categories for each road in layer 3
v.category in=myroads_net out=myroads_net_time opt=add cat=1 layer=3 type=line
# add new table for layer 3
v.db.addtable myroads_net_time layer=3 col=&quot;cat integer,label varchar(43),length double precision,speed double precision,cost double precision,bcost double precision&quot;
# copy road type to layer 3
v.to.db myroads_net_time layer=3 qlayer=1 opt=query qcolumn=label columns=label
# upload road length in miles
v.to.db myroads_net_time layer=3 type=line option=length col=length unit=miles
# set speed limits in miles / hour
v.db.update myroads_net_time layer=3 col=speed val=&quot;5.0&quot;
v.db.update myroads_net_time layer=3 col=speed val=&quot;75.0&quot; where=&quot;label=’interstate’&quot;
v.db.update myroads_net_time layer=3 col=speed val=&quot;75.0&quot; where=&quot;label=’primary highway, hard surface’&quot;
v.db.update myroads_net_time layer=3 col=speed val=&quot;50.0&quot; where=&quot;label=’secondary highway, hard surface’&quot;
v.db.update myroads_net_time layer=3 col=speed val=&quot;25.0&quot; where=&quot;label=’light-duty road, improved surface’&quot;
v.db.update myroads_net_time layer=3 col=speed val=&quot;5.0&quot; where=&quot;label=’unimproved road’&quot;
# define traveling costs as traveling time in minutes:
# set forward costs
v.db.update myroads_net_time layer=3 col=cost val=&quot;length / speed * 60&quot;
# set backward costs
v.db.update myroads_net_time layer=3 col=bcost val=&quot;length / speed * 60&quot;
# ... the ’start’ and ’end’ nodes have category number 1 and 2
# Shortest path: ID as first number, then cat1 and cat2
echo &quot;1 1 2&quot; | v.net.path myroads_net_time arc_layer=3 node_layer=2 out=mypath
# Fastest path: ID as first number, then cat1 and cat2
echo &quot;1 1 2&quot; | v.net.path myroads_net_time arc_layer=3 node_layer=2 arc_column=cost arc_backward_column=bcost out=mypath_time
</pre><p>To display the result, run for example:
</p><pre>g.region vector=myroads_net
d.mon x0
d.vect myroads_net
# show shortest path
d.vect mypath col=red width=2
# show fastest path
d.vect mypath_time col=blue width=2
# start and end point
d.vect myroads_net icon=basic/triangle fcol=green size=12 layer=2
d.font font=Vera
d.vect startend disp=cat type=point lsize=14 layer=2
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.path,</i> <i>v.net,</i> <i>v.net.alloc,</i> <i>v.net.iso,</i> <i>v.net.salesman,</i> <i>v.net.steiner,</i> <i>v.to.db</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Documentation: Markus Neteler, Markus Metz</p> <h3>TURNS SUPPORT</h3>
<p>The turns support was implemnented as part of GRASS GIS turns cost project at Czech Technical University in Prague, Czech Republic.</p>
<p>Implementation: Stepan Turek <br/> Documentation: Lukas Bocan, Eliska Kyzlikova, Viera Bejdova <br/> Mentor: Martin Landa</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.path source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
