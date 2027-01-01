---
title: "v.net.alloc(1)"
name: "v-net-alloc"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-alloc/"
description: "v.net.alloc – Allocates subnets for nearest centers. Center node must be opened (costs >= 0). Costs of center node are used in calculation."
---

<p><i></i><b>v.net.alloc</b> - Allocates subnets for nearest centers. <br/> Center node must be opened (costs &gt;= 0). Costs of center node are used in calculation.</p> <h2>KEYWORDS</h2>
<p>vector, network, cost allocation</p> <h2>SYNOPSIS</h2>
<p>v.net.alloc v.net.alloc --help v.net.alloc [-tgu] input=name output=name [method=string] center_cats=range arc_layer=string arc_type=string[,string,...] node_layer=string [arc_column=name] [arc_backward_column=name] [node_column=name] [turn_layer=string] [turn_cat_layer=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Use turntable</dd> 
<dt><b>-g</b></dt> 
<dd>Use geodesic calculation for longitude-latitude projects</dd> 
<dt><b>-u</b></dt> 
<dd>Create unique categories and attribute table <br/> Default: same category like nearest center</dd> 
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
<p><i>v.net.alloc</i> allocates subnets for nearest centers. Center nodes must be opened (costs &gt;= 0). Costs of center nodes are used in the calculation.</p>
<p>Costs may be either line lengths, or attributes saved in a database table. These attribute values are taken as costs of whole segments, not as costs to traverse a length unit (e.g. meter) of the segment. For example, if the speed limit is 100 km / h, the cost to traverse a 10 km long road segment must be calculated as <br/> length / speed = 10 km / (100 km/h) = 0.1 h. <br/> Supported are cost assignments for both arcs and nodes, and also different costs for both directions of a vector line. For areas, costs will be calculated along boundary lines.</p>
<p>The input vector needs to be prepared with <i>v.net operation=connect</i> in order to connect points representing center nodes to the network.</p>
<p>The nearest center can be determined using either costs from the nearest center or costs to the nearest center with option <b>method</b>. See example below.</p>
<p>By default, the category value of the nearest center is used as category value for output lines. With the <b>-u</b> flag, output lines become unique categories and an attribute table is created with the fields <i>cat, ocat, center</i>. The <i>ocat</i> field holds the original line category in <b>arc_layer</b> and the <i>center</i> field holds the center category in <b>node_layer</b>. Additionally, original line categories are copied from the input <b>arc_layer</b> to layer 2 in the output, together with any attribute table.</p>
<p>Application of flag <b>-t</b> enables a turntable support. This flag requires additional parameters <b>turn_layer</b> and <b>turn_cat_layer</b> that are otherwise ignored. The turntable allows to model e.g. traffic code, where some turns may be prohibited. This means that the input layer is expanded by turntable with costs of every possible turn on any possible node (intersection) in both directions. Turntable can be created by the <i>v.net</i> module. For more information about turns in the vector network analyses see wiki page.</p> <h2>NOTES</h2>
<p>Nodes and arcs can be closed using cost = -1.</p>
<p>Center nodes can also be assigned to vector nodes using <i>wxGUI vector digitizer</i>.</p> <h2>EXAMPLES</h2>
<p>1. Subnetwork allocation using distance:</p>
<p>2. Subnetwork allocation using traveling time:</p>
<p>Example 1: <i>Calculating subnets for 3 center nodes using distances</i> <br/>
</p>
<pre># Spearfish
# center nodes:
echo &quot;591235.5|4926306.62|1
596591.8|4917042.5|2
602722.9|4923544.2|3&quot; | v.in.ascii in=- out=centernodes
g.copy vect=roads,myroads
# connect points to network
v.net myroads points=centernodes out=myroads_net op=connect thresh=200
# allocate, specifying range of center cats (easier to catch all):
v.net.alloc myroads_net out=myroads_net_alloc center_cats=1-100000 node_layer=2
# report categories
v.category myroads_net_alloc option=report
</pre><p>To display the result, run for example:
</p><pre># show result
g.region vector=myroads_net
d.mon x0
d.vect myroads_net layer=1
# the result has to be selected by category number of the relevant node:
d.vect myroads_net_alloc cat=1 col=red layer=1
d.vect myroads_net_alloc cat=2 col=green layer=1
d.vect myroads_net_alloc cat=3 col=yellow layer=1
# center nodes
d.vect myroads_net col=red icon=basic/triangle fcol=green size=12 layer=2
</pre>
<p>Example 2: <i>Calculating subnets for 3 center nodes using traveling time</i> <br/>
</p>
<pre># Spearfish
# center nodes:
echo &quot;591235.5|4926306.62|1
596591.8|4917042.5|2
602722.9|4923544.2|3&quot; | v.in.ascii in=- out=centernodes
g.copy vect=roads,myroads
# create lines map connecting points to network
v.net myroads points=centernodes out=myroads_net op=connect thresh=500 arc_layer=1 node_layer=2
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
# subnetwork allocation with fastest paths
v.net.alloc in=myroads_net_time arc_layer=3 node_layer=2 arc_column=cost arc_backward_column=bcost out=myroads_net_alloc_time center_cats=1-3
</pre><p>To display the result, run for example:
</p><pre># show result
g.region vector=myroads_net
d.mon x0
d.vect myroads_net type=line layer=1
# the result has to be selected by category number of the relevant node:
d.vect myroads_net_alloc_time cat=1 col=red layer=1
d.vect myroads_net_alloc_time cat=2 col=green layer=1
d.vect myroads_net_alloc_time cat=3 col=yellow layer=1
# center nodes
d.vect myroads_net_time col=red icon=basic/triangle fcol=green size=12 type=point layer=2
</pre>
<p>Example 3: <i>Differences between costs from centers and costs to centers</i> <br/> Each lane of the two-lane road is a one-way road.</p>
<p>1. Subnetwork allocation from centers:</p>
<p>A center reaches any point following the one-way lanes.</p>
<p>2. Subnetwork allocation to centers:</p>
<p>Any node reaches reaches the nearest center following the one-way lanes.</p>
<p>In case of an accident, the ambulance should come from the nearest ’from’ hospital and go to the nearest ’to’ hospital. <br/>
</p>
<pre># North Carolina
# center nodes are hospitals:
# connect hospitals to streets as layer 2
v.net input=streets_wake points=hospitals output=streets_hospitals operation=connect thresh=400 arc_layer=1 node_layer=2
v.to.db map=streets_hospitals layer=1 type=line option=cat columns=cat
# close oneway roads
v.db.update map=streets_hospitals column=TF_COST value=-1 where=&quot;ONE_WAY = ’FT’&quot;
v.db.update map=streets_hospitals column=FT_COST value=-1 where=&quot;ONE_WAY = ’TF’&quot;
# add costs to newly created lines
v.db.update map=streets_hospitals column=TF_COST value=0 where=&quot;cat &gt; 49746&quot;
v.db.update map=streets_hospitals column=FT_COST value=0 where=&quot;cat &gt; 49746&quot;
# from centers
v.net.alloc in=streets_hospitals out=streets_hospitals_alloc_from center_cats=1-10000 arc_column=FT_COST arc_backward_column=TF_COST
# to centers
v.net.alloc in=streets_hospitals out=streets_hospitals_alloc_to method=to center_cats=1-10000 arc_column=FT_COST arc_backward_column=TF_COST
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.path,</i> <i>v.net,</i> <i>v.net.iso,</i> <i>v.net.path,</i> <i>v.net.steiner,</i> <i>v.net.salesman</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Documentation: Markus Neteler, Markus Metz</p> <h3>TURNS SUPPORT</h3>
<p>The turns support was implemnented as part of GRASS GIS turns cost project at Czech Technical University in Prague, Czech Republic. Eliska Kyzlikova, Stepan Turek, Lukas Bocan and Viera Bejdova participated at the project. Implementation: Stepan Turek Documentation: Lukas Bocan Mentor: Martin Landa</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.alloc source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
