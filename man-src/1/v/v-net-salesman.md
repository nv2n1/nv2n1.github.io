---
title: "v.net.salesman(1)"
name: "v-net-salesman"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-salesman/"
description: "v.net.salesman – Creates a cycle connecting given nodes (Traveling salesman problem). Note that TSP is NP-hard, heuristic algorithm is used by this module and created cycle may be sub optimal"
---

<p><i></i><b>v.net.salesman</b> - Creates a cycle connecting given nodes (Traveling salesman problem). <br/> Note that TSP is NP-hard, heuristic algorithm is used by this module and created cycle may be sub optimal</p> <h2>KEYWORDS</h2>
<p>vector, network, salesman</p> <h2>SYNOPSIS</h2>
<p>v.net.salesman v.net.salesman --help v.net.salesman [-tg] input=name output=name center_cats=range arc_layer=string arc_type=string[,string,...] node_layer=string [arc_column=string] [arc_backward_column=string] [turn_layer=string] [turn_cat_layer=string] [sequence=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Use turntable</dd> 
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
<dt><b>center_cats</b>=<i>range</i> <b>[required]</b></dt> 
<dd>Category values <br/> Categories of points (’cities’) on nodes (layer is specified by nlayer)</dd> 
<dt><b>arc_layer</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>arc_type</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Arc type <br/> Input feature type <br/> Options: <i>line, boundary</i> <br/> Default: <i>line,boundary</i></dd> 
<dt><b>node_layer</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Node layer (used for cities) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>arc_column</b>=<i>string</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>string</i></dt> 
<dd>EXPERIMENTAL: Arc backward direction cost column (number)</dd> 
<dt><b>turn_layer</b>=<i>string</i></dt> 
<dd>Layer with turntable <br/> Relevant only with -t flag <br/> Default: <i>3</i></dd> 
<dt><b>turn_cat_layer</b>=<i>string</i></dt> 
<dd>Layer with unique categories used in turntable <br/> Relevant only with -t flag <br/> Default: <i>4</i></dd> 
<dt><b>sequence</b>=<i>name</i></dt> 
<dd>Name for output file holding node sequence (&quot;-&quot; for stdout)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.salesman</i> calculates the optimal route to visit nodes on a vector network.</p>
<p>Costs may be either line lengths or attributes saved in a database table. These attribute values are taken as costs of whole segments, not as costs to traverse a length unit (e.g. meter) of the segment. For example, if the speed limit is 100 km / h, the cost to traverse a 10 km long road segment must be calculated as <br/> length / speed = 10 km / (100 km/h) = 0.1 h. <br/> Supported are cost assignments for arcs, and also different costs for both directions of a vector line. For areas, costs will be calculated along boundary lines.</p>
<p>The input vector needs to be prepared with <i>v.net operation=connect</i> in order to connect points representing center nodes to the network.</p>
<p>Points specified by category must be exactly on network nodes, and the input vector map needs to be prepared with <i>v.net operation=connect</i>.</p>
<p>The flag <b>-t</b> enables turntable support. This flag requires additional parameters, <b>turn_layer</b> and <b>turn_cat_layer</b>, that are otherwise ignored. The turntable allows to model e.g. traffic code, where some turns may be prohibited. This means that the input layer is expanded by turntable with costs of every possible turn on any possible node (intersection) in both directions. Turntable can be created by the <i>v.net</i> module. For more information about turns in the vector network analyses see wiki page.</p> <h2>NOTES</h2>
<p>Arcs can be closed using cost = -1. Turns support: The costs of turns on visiting nodes are not taken in account.</p> <h2>EXAMPLE</h2>
<p>Traveling salesman for 6 digitized nodes (Spearfish):</p>
<p>Shortest path, along unimproved roads:</p>
<p>Fastest path, along highways:</p>
<p>Searching for the shortest path using distance and the fastest path using traveling time according to the speed limits of different road types: <br/>
</p>
<pre># Spearfish
g.copy vect=roads,myroads
# we have 6 locations to visit on our trip
echo &quot;1|601653.5|4922869.2|a
2|608284|4923776.6|b
3|601845|4914981.9|c
4|596270|4917456.3|d
5|593330.8|4924096.6|e
6|598005.5|4921439.2|f&quot; | v.in.ascii in=- cat=1 x=2 y=3 out=centers col=&quot;cat integer, \
                         east double precision, north double precision, label varchar(43)&quot;
# verify data preparation
v.db.select centers
v.category centers op=report
# type       count        min        max
# point          6          1          6
# create lines map connecting points to network (on layer 2)
v.net myroads points=centers out=myroads_net op=connect thresh=500
v.category myroads_net op=report
# Layer / table: 1 / myroads_net
# type       count        min        max
# line         837          1          5
#
# Layer: 2
# type       count        min        max
# point          6          1          5
# find the shortest path
v.net.salesman myroads_net center_cats=1-6 out=mysalesman_distance
# set up costs as traveling time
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
# find the fastest path
v.net.salesman myroads_net_time arc_layer=3 node_layer=2 arc_column=cost arc_backward_column=bcost center_cats=1-6 out=mysalesman_time
</pre><p>To display the result, run for example:
</p><pre># Display the results
g.region vector=myroads_net
# shortest path
d.mon x0
d.vect myroads_net
d.vect centers -c icon=basic/triangle
d.vect mysalesman_distance col=green width=2
d.font Vera
d.vect centers col=red disp=attr attrcol=label lsize=12
# fastest path
d.mon x1
d.vect myroads_net
d.vect centers -c icon=basic/triangle
d.vect mysalesman_time col=green width=2
d.font Vera
d.vect centers col=red disp=attr attrcol=label lsize=12
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.path,</i> <i>v.net,</i> <i>v.net.alloc,</i> <i>v.net.iso,</i> <i>v.net.path,</i> <i>v.net.steiner</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Markus Metz <br/> Documentation: Markus Neteler, Markus Metz</p> <h3>TURNS SUPPORT</h3>
<p>The turns support was implemented as part of GRASS GIS turns cost project at Czech Technical University in Prague, Czech Republic. <br/> Eliska Kyzlikova, Stepan Turek, Lukas Bocan and Viera Bejdova participated in the project.</p>
<p>Implementation: Stepan Turek <br/> Documentation: Lukas Bocan <br/> Mentor: Martin Landa</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.salesman source code (history)</p>
<p>Latest change: Thursday Feb 13 14:10:24 2025 in commit: c0fe7d746d0e4b334ec160652469b3ced51e03b2</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
