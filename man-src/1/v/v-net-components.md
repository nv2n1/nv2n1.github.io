---
title: "v.net.components(1)"
name: "v-net-components"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-components/"
description: "v.net.components – Computes strongly and weakly connected components in the network."
---

<p><i></i><b>v.net.components</b> - Computes strongly and weakly connected components in the network.</p> <h2>KEYWORDS</h2>
<p>vector, network, components</p> <h2>SYNOPSIS</h2>
<p>v.net.components v.net.components --help v.net.components [-a] input=name [arc_layer=string] [node_layer=string] [arc_column=name] [arc_backward_column=name] [node_column=string] output=name method=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Add points on nodes</dd> 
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
<dt><b>node_column</b>=<i>string</i></dt> 
<dd>Node cost column (number)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Type of components <br/> Options: <i>weak, strong</i> <br/> <b>weak</b>: Weakly connected components <br/> <b>strong</b>: Strongly connected components</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.components</i> computes the weakly and strongly connected components in a network.</p> <h2>NOTES</h2>
<p>Two nodes, <i>u</i> and <i>v</i> are in the same strongly connected component if there are directed paths from <i>u</i> to <i>v</i> and from <i>v</i> to <i>u</i>. The nodes are in the same weakly connected component if, ignoring edge directions, there is a path between them.</p>
<p>The type of components is specified by <b>method</b> parameter. <i>v.net.components</i> creates a table and links it to layer 1. This table contains only two integer columns: <i>cat</i> and <i>comp</i>. If a point or both endpoints of a line belong to the same component then the point/line is written to the output map and appropriate information is stored in the table. If <b>-a</b> flag is set then new points are added on the nodes without points. These points have category numbers larger than any category used in the input map.</p>
<p>One-way roads can be defined by assigning a cost of -1 to the appropriate cost column (<b>arc_column</b> or <b>arc_backward_column</b>). This affects only strongly connected components. Network nodes can be closed by assigning a cost of -1 to the node cost column. All nodes with a cost &lt; 0 can not be traversed and are end points, while all nodes with a cost ≥ 0 can be traversed. This affects both weakly and strongly connected components.</p> <h2>EXAMPLES</h2>
<p>Any road network should form a single strongly connected component. Otherwise, it is impossible to travel between some places. <br/>
</p>
<pre>v.net.components input=roads output=roads_components method=strong
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net,</i> <i>v.category</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.components source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
