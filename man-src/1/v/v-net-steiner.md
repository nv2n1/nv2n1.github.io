---
title: "v.net.steiner(1)"
name: "v-net-steiner"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-steiner/"
description: "v.net.steiner – Creates Steiner tree for the network and given terminals. Note that ’Minimum Steiner Tree’ problem is NP-hard and heuristic algorithm is used in this module so the result may be sub optimal."
---

<p><i></i><b>v.net.steiner</b> - Creates Steiner tree for the network and given terminals. <br/> Note that ’Minimum Steiner Tree’ problem is NP-hard and heuristic algorithm is used in this module so the result may be sub optimal.</p> <h2>KEYWORDS</h2>
<p>vector, network, steiner tree</p> <h2>SYNOPSIS</h2>
<p>v.net.steiner v.net.steiner --help v.net.steiner [-g] input=name output=name [arc_type=string[,string,...]] [arc_layer=string] [node_layer=string] [acolumn=string] terminal_cats=range [npoints=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>arc_type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Arc type <br/> Input feature type <br/> Options: <i>line, boundary</i> <br/> Default: <i>line,boundary</i></dd> 
<dt><b>arc_layer</b>=<i>string</i></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>node_layer</b>=<i>string</i></dt> 
<dd>Node layer (used for terminals) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>acolumn</b>=<i>string</i></dt> 
<dd>Arcs’ cost column (for both directions)</dd> 
<dt><b>terminal_cats</b>=<i>range</i> <b>[required]</b></dt> 
<dd>Category values <br/> Categories of points on terminals (layer is specified by nlayer)</dd> 
<dt><b>npoints</b>=<i>integer</i></dt> 
<dd>Number of Steiner points (-1 for all possible) <br/> Default: <i>-1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.steiner</i> calculates the optimal connection of nodes on a vector network.</p>
<p>A Steiner tree is used to calculate the minimum-cost vector network connecting some number of end nodes in a network framework. For example it could be used to find the path following a road system which will minimize the amount of fibre optic cable needed to connect a series of satellite offices.</p>
<p>Costs may be either line lengths, or attributes saved in a database table. These attribute values are taken as costs of whole segments, not as costs to traverse a length unit (e.g. meter) of the segment. For example, if the speed limit is 100 km / h, the cost to traverse a 10 km long road segment must be calculated as length / speed = 10 km / (100 km/h) = 0.1 h. Supported are cost assignments for both arcs and nodes. For areas, costs will be calculated along boundary lines.</p>
<p>Points representing nodes must be exactly on network nodes, and the input vector map needs to be prepared with <i>v.net operation=connect</i>.</p> <h2>NOTES</h2>
<p>Current implementation of obtaining Steiner tree is not memory efficient. An attempt to run module on a network with large number of intersections thus might result in failure to allocate memory or out of memory condition.</p> <h2>EXAMPLE</h2>
<p>Steiner tree for 6 digitized nodes (Spearfish):</p>
<p>Shortest path, along unimproved roads:</p>
<p>Fastest path, along highways:</p>

<pre># Spearfish
g.copy vect=roads,myroads
# we have 6 locations to allocate
echo &quot;1|601653.5|4922869.2|a
2|608284|4923776.6|b
3|601845|4914981.9|c
4|596270|4917456.3|d
5|593330.8|4924096.6|e
6|598005.5|4921439.2|f&quot; | v.in.ascii in=- cat=1 x=2 y=3 out=centers col=&quot;cat integer, \
                         east double precision, north double precision, label varchar(43)&quot;
v.db.select centers
v.category centers op=report
# type       count        min        max
# point          6          1          6
# create lines map connecting points to network (on layer 2)
v.net myroads points=centers out=myroads_net op=connect thresh=500
# set up costs as traveling time
# create unique categories for each road in layer 3
v.category in=myroads_net out=myroads_net_time opt=add cat=1 layer=3 type=line
# add new table for layer 3
v.db.addtable myroads_net_time layer=3 col=&quot;cat integer,label varchar(43),length double precision,speed double precision,cost double precision&quot;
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
v.db.update myroads_net_time layer=3 col=cost val=&quot;length / speed * 60&quot;
# shortest path
v.net.steiner myroads_net_time arc_layer=3 node_layer=2 terminal_cats=1-6 out=mysteiner_distance
# fastest path
v.net.steiner myroads_net_time arc_layer=3 node_layer=2 acol=cost terminal_cats=1-6 out=mysteiner_time
</pre><p>To display the result, run for example:
</p><pre># display the results
g.region vector=myroads_net
# shortest path
d.mon x0
d.vect myroads_net
d.vect -c centers icon=basic/triangle
d.font Vera
d.vect centers col=red disp=attr attrcol=label lsize=12
d.vect mysteiner_distance col=blue width=2
# fastest path
d.mon x1
d.vect myroads_net
d.vect -c centers icon=basic/triangle
d.font Vera
d.vect centers col=red disp=attr attrcol=label lsize=12
d.vect mysteiner_time col=blue width=2
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.path,</i> <i>v.net,</i> <i>v.net.alloc,</i> <i>v.net.iso,</i> <i>v.net.path,</i> <i>v.net.salesman</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Documentation: Markus Neteler, Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.steiner source code (history)</p>
<p>Latest change: Thursday Feb 13 14:10:24 2025 in commit: c0fe7d746d0e4b334ec160652469b3ced51e03b2</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
