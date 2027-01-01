---
title: "v.net.connectivity(1)"
name: "v-net-connectivity"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-connectivity/"
description: "v.net.connectivity – Computes vertex connectivity between two sets of nodes in the network."
---

<p><i></i><b>v.net.connectivity</b> - Computes vertex connectivity between two sets of nodes in the network.</p> <h2>KEYWORDS</h2>
<p>vector, network, connectivity</p> <h2>SYNOPSIS</h2>
<p>v.net.connectivity v.net.connectivity --help v.net.connectivity input=name [arc_layer=string] [node_layer=string] [arc_column=name] [arc_backward_column=name] output=name [node_column=name] [set1_cats=range] [set1_where=sql_query] [set2_cats=range] [set2_where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>arc_column</b>=<i>name</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>name</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>node_column</b>=<i>name</i></dt> 
<dd>Node cost column (number)</dd> 
<dt><b>set1_cats</b>=<i>range</i></dt> 
<dd>Set1 category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>set1_where</b>=<i>sql_query</i></dt> 
<dd>Set1 WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>set2_cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Set2 category values</dd> 
<dt><b>set2_where</b>=<i>sql_query</i></dt> 
<dd>Set2 WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.connectivity</i> computes vertex connectivity between two sets, i.e. the minimum number of vertices whose removal would separate two given sets.</p> <h2>NOTES</h2>
<p>Two sets (<i>set1</i> and <i>set2</i>) are specified by respective <b>layer</b>, <b>where</b> and <b>cats</b> parameters. Similarly to v.net.flow module, capacities of nodes can be given by <b>node_column</b> option. <i>v.net.connectivity</i> finds the set of nodes of minimum total capacitiy separating the two given sets and outputs map containing points on the positions of these nodes. Default capacity, which is used when no column is specified, is one.</p> <h2>EXAMPLE</h2>
<p>The following command finds the minimum number of intersections separating roads on the left bank from roads on the right bank. <br/>
</p>
<pre>v.net.connectivity input=roads output=roads_conn set1_where=&quot;bank=left&quot; \
      set2_where=&quot;bank=right&quot;
</pre>

<pre>v.net.connectivity input=airtraffic output=connectivity \
      set1_where=&quot;name=JFK&quot; set2_where=&quot;name=Heathrow&quot; node_column=capacity
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net,</i> <i>v.net.flow,</i> <i>v.net.bridge</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.connectivity source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
