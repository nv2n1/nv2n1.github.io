---
title: "v.net.iso(1)"
name: "v-net-iso"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-iso/"
description: "v.net.iso – Splits subnets for nearest centers by cost isolines. Splits net to bands between cost isolines (direction from center). Center node must be opened (costs >= 0). Costs of center node are used in calculation."
---

<p><i></i><b>v.net.iso</b> - Splits subnets for nearest centers by cost isolines. <br/> Splits net to bands between cost isolines (direction from center). Center node must be opened (costs &gt;= 0). Costs of center node are used in calculation.</p> <h2>KEYWORDS</h2>
<p>vector, network, cost allocation, isolines</p> <h2>SYNOPSIS</h2>
<p>v.net.iso v.net.iso --help v.net.iso [-tgu] input=name output=name [method=string] center_cats=range costs=integer[,integer,...] arc_layer=string arc_type=string[,string,...] node_layer=string [arc_column=name] [arc_backward_column=name] [node_column=name] [turn_layer=string] [turn_cat_layer=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Use turntable</dd> 
<dt><b>-g</b></dt> 
<dd>Use geodesic calculation for longitude-latitude projects</dd> 
<dt><b>-u</b></dt> 
<dd>Create unique categories and attribute table <br/> Default: one category for each iso-band</dd> 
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
<dd>Use costs from centers or costs to centers <br/> Options: <i>from, to</i> <br/> Default: <i>from</i></dd> 
<dt><b>center_cats</b>=<i>range</i> <b>[required]</b></dt> 
<dd>Category values <br/> Categories of centers (points on nodes) to which net will be allocated, layer for this categories is given by nlayer option</dd> 
<dt><b>costs</b>=<i>integer[,</i><i>integer</i>,...] <b>[required]</b></dt> 
<dd>Costs for isolines</dd> 
<dt><b>arc_layer</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>arc_type</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Arc type <br/> Input feature type <br/> Options: <i>line, boundary</i> <br/> Default: <i>line,boundary</i></dd> 
<dt><b>node_layer</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Node layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>arc_column</b>=<i>name</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>name</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>name</i></dt> 
<dd>Node cost column (number)</dd> 
<dt><b>turn_layer</b>=<i>string</i></dt> 
<dd>Layer with turntable <br/> Relevant only with -t flag <br/> Default: <i>3</i></dd> 
<dt><b>turn_cat_layer</b>=<i>string</i></dt> 
<dd>Layer with unique categories used in turntable <br/> Relevant only with -t flag <br/> Default: <i>4</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.iso</i> splits a network into bands between cost isolines (distance from center). Center nodes must be opened (costs &gt;= 0). The costs of center nodes are used in the calculation.</p>
<p>Costs may be either line lengths, or attributes saved in a database table. These attribute values are taken as costs of whole segments, not as costs to traverse a length unit (e.g. meter) of the segment. For example, if the speed limit is 100 km / h, the cost to traverse a 10 km long road segment must be calculated as <br/> length / speed = 10 km / (100 km/h) = 0.1 h. <br/> Supported are cost assignments for both arcs and nodes, and also different costs for both directions of a vector line. For areas, costs will be calculated along boundary lines.</p>
<p>The input vector needs to be prepared with <i>v.net operation=connect</i> in order to connect points representing center nodes to the network.</p>
<p>The nearest center can be determined using either costs from the nearest center or costs to the nearest center with option <b>method</b>.</p>
<p>By default, the iso band number is used as category value for output lines. With the <b>-u</b> flag, output lines become unique categories and an attribute table is created with the fields <i>cat, ocat,</i> <i>center, isonr, isolbl</i>. The <i>ocat</i> field holds the original line category in <b>arc_layer</b>, the <i>center</i> field holds the center category in <b>node_layer</b>, the <i>isonr</i> field holds the iso band number and the <i>isolbl</i> field holds a label for the isoband. Additionally, original line categories are copied from the input <b>arc_layer</b> to layer 2 in the output, together with any attribute table.</p>
<p>Application of flag <b>-t</b> enables a turntable support. This flag requires additional parameters <b>turn_layer</b> and <b>turn_cat_layer</b> that are otherwise ignored. The turntable allows to model e.g. traffic code, where some turns may be prohibited. This means that the input layer is expanded by turntable with costs of every possible turn on any possible node (intersection) in both directions. Turntable can be created by the <i>v.net</i> module. For more information about turns in the vector network analyses see wiki page.</p> <h2>NOTES</h2>
<p>Nodes and arcs can be closed using cost = -1.</p>
<p>Nodes must be on the isolines.</p> <h2>EXAMPLES</h2>
<p>The map must contain at least one center (point) on the vector network which can be patched into with v.net.</p>
<p>Isonetwork using distance:</p>
<p>Isonetwork using time:</p> <h3>Subdivision of a network using distance:</h3>
<pre># Spearfish
# start node:
echo &quot;591280.5|4926396.0|1&quot; | v.in.ascii in=- out=startnode
g.copy vect=roads,myroads
# connect point to network
v.net myroads points=startnode out=myroads_net op=connect thresh=200
# define iso networks using distance:
v.net.iso input=myroads_net output=myroads_net_iso center_cats=1-100000 costs=1000,2000,5000
</pre>
<p>The network is divided into 4 categories: <br/>
</p>
<pre>v.category myroads_net_iso option=report
# ... reports 4 categories:
#cat | distance from point in meters
#1          0 - &lt; 1000
#2       1000 - &lt; 2000
#3       2000 - &lt; 5000
#4             &gt;= 5000
</pre>
<p>To display the result, run for example: <br/>
</p>
<pre>g.region n=4928200 s=4922300 w=589200 e=596500
d.mon x0
d.vect myroads_net_iso col=blue   cats=1
d.vect myroads_net_iso col=green  cats=2
d.vect myroads_net_iso col=orange cats=3
d.vect myroads_net_iso col=magenta  cats=4
d.vect myroads_net col=red icon=basic/triangle fcol=green size=12 layer=2
</pre> <h3>Subdivision of a network using traveling time:</h3>
<p>Prepare the network as above: <br/>
</p>
<pre># Spearfish
# start node:
echo &quot;591280.5|4926396.0|1&quot; | v.in.ascii in=- out=startnode
g.copy vect=roads,myroads
# connect point to network
v.net myroads points=startnode out=myroads_net op=connect thresh=200
</pre>
<p>Define costs as traveling time dependent on speed limits: <br/>
</p>
<pre># set up costs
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
# define iso networks using traveling time:
v.net.iso input=myroads_net_time output=myroads_net_iso_time arc_layer=3 node_layer=2 arc_column=cost arc_backward_column=bcost center_cats=1-100000 costs=1,2,5
</pre>
<p>To display the result, run for example: <br/>
</p>
<pre># add table with labels and coloring
v.db.addtable myroads_net_iso_time columns=&quot;cat integer,trav_time varchar(20),GRASSRGB varchar(11)&quot;
# labels
v.db.update map=myroads_net_iso_time layer=1 column=trav_time value=&quot;0 - 1&quot; where=&quot;cat = 1&quot;
v.db.update map=myroads_net_iso_time layer=1 column=trav_time value=&quot;1 - 2&quot; where=&quot;cat = 2&quot;
v.db.update map=myroads_net_iso_time layer=1 column=trav_time value=&quot;2 - 5&quot; where=&quot;cat = 3&quot;
v.db.update map=myroads_net_iso_time layer=1 column=trav_time value=&quot;&gt; 5&quot; where=&quot;cat = 4&quot;
# colors
# cats=1: blue
v.db.update map=myroads_net_iso_time layer=1 column=GRASSRGB value=&quot;000:000:255&quot; where=&quot;cat = 1&quot;
# cats=2: green
v.db.update map=myroads_net_iso_time layer=1 column=GRASSRGB value=&quot;000:255:000&quot; where=&quot;cat = 2&quot;
# cats=3: orange
v.db.update map=myroads_net_iso_time layer=1 column=GRASSRGB value=&quot;255:128:000&quot; where=&quot;cat = 3&quot;
# cats=4: magenta
v.db.update map=myroads_net_iso_time layer=1 column=GRASSRGB value=&quot;255:000:255&quot; where=&quot;cat = 4&quot;
# show results
g.region n=4928200 s=4922300 w=589200 e=596500
d.mon x0
d.vect myroads_net_iso_time layer=1 -a rgb_col=GRASSRGB
d.vect myroads_net col=red icon=basic/triangle fcol=green size=12 layer=2
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.path,</i> <i>v.net,</i> <i>v.net.alloc,</i> <i>v.net.path,</i> <i>v.net.salesman,</i> <i>v.net.steiner,</i> <i>v.patch</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Documentation: Markus Neteler, Markus Metz</p> <h3>TURNS SUPPORT</h3>
<p>The turns support was implemnented as part of GRASS GIS turns cost project at Czech Technical University in Prague, Czech Republic. Eliska Kyzlikova, Stepan Turek, Lukas Bocan and Viera Bejdova participated at the project. Implementation: Stepan Turek Documentation: Lukas Bocan Mentor: Martin Landa</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.iso source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
