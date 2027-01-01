---
title: "v.net.flow(1)"
name: "v-net-flow"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-flow/"
description: "v.net.flow – Computes the maximum flow between two sets of nodes in the network."
---

<p><i></i><b>v.net.flow</b> - Computes the maximum flow between two sets of nodes in the network.</p> <h2>KEYWORDS</h2>
<p>vector, network, flow</p> <h2>SYNOPSIS</h2>
<p>v.net.flow v.net.flow --help v.net.flow input=name [arc_layer=string] [node_layer=string] output=name cut=name [arc_column=name] [arc_backward_column=name] [node_column=name] [source_cats=range] [source_where=sql_query] [sink_cats=range] [sink_where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>arc_layer</b>=<i>string</i></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>node_layer</b>=<i>string</i></dt> 
<dd>Node layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>cut</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map containing a minimum cut</dd> 
<dt><b>arc_column</b>=<i>name</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>name</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>name</i></dt> 
<dd>Node cost column (number)</dd> 
<dt><b>source_cats</b>=<i>range</i></dt> 
<dd>Source category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>source_where</b>=<i>sql_query</i></dt> 
<dd>Source WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>sink_cats</b>=<i>range</i></dt> 
<dd>Sink category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>sink_where</b>=<i>sql_query</i></dt> 
<dd>Sink WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.flow</i> computes the maximum flow and minimum cut between two sets of nodes.</p> <h2>NOTES</h2>
<p>The two sets of nodes are called <i>sources</i> and <i>sink</i> and <i>v.net.flow</i> finds the maximum flow from the former to the latter ones. Edge capacities can be specified by <b>arc_column</b> for forward direction and <b>arc_backward_column</b> for backward direction. If the latter parameter is omitted then the same capacity is used in either direction. The sets are given by the respective <b>cats</b>, <b>layer</b> and <b>where</b> parameters. Maximum flow corresponds to the maximum amount of water possibly flowing through the network preserving the capacity constraints and minimum cut to the set of edges of minimum total capacity completely separating sources from sinks. The cut produced by this module corresponds to the first fully saturated edges from sources to sinks. An attribute table containing the flow information is linked to the <b>output</b> map. The table consists of two columns: <i>cat</i> and <i>flow</i> and stores the flow along each line. Negative flow means that &quot;water&quot; is flowing in the backward direction. <b>Cut</b> map contains the edges in the minimum cut. <br/> A famous result says that the total amount of water flowing is equal to the minimum cut.</p> <h2>EXAMPLES</h2>
<p>Find maximum flow from factories to stores using SPEED for the capacities. <br/>
</p>
<pre>v.net.flow input=roads output=roads_flow cut=roads_cut arc_column=SPEED \
           source_where=&quot;type=factory&quot; sink_where=&quot;type=store&quot;
</pre>
<p>If all the capacties are one then the minimum cut corresponds to the minimum number of edges separating sources from sinks. <br/>
</p>
<pre>v.net.flow input=network output=flow cut=cut arc_column=ones \
           source_cats=1-10 sink_cats=100-100
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net,</i> <i>v.net.connectivity</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.flow source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
