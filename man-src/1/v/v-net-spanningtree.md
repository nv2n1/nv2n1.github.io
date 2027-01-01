---
title: "v.net.spanningtree(1)"
name: "v-net-spanningtree"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-spanningtree/"
description: "v.net.spanningtree – Computes minimum spanning tree for the network."
---

<p><i></i><b>v.net.spanningtree</b> - Computes minimum spanning tree for the network.</p> <h2>KEYWORDS</h2>
<p>vector, network, spanning tree</p> <h2>SYNOPSIS</h2>
<p>v.net.spanningtree v.net.spanningtree --help v.net.spanningtree [-g] input=name output=name [arc_layer=string] [node_layer=string] [arc_column=name] [node_column=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>arc_column</b>=<i>name</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>node_column</b>=<i>name</i></dt> 
<dd>Node cost column (number)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.spanningtree</i> finds the minimum spanning tree in a network.</p> <h2>NOTES</h2>
<p>A spanning tree is a minimum cost subnetwork connecting all nodes in an undirected network (same forward and backward costs). If a network is disconnected then the module computes the minimum spanning tree for each (weakly) connected component. So, strictly speaking, <i>v.net.spanningtree</i> does not compute spanning tree but a spanning forest. As the name suggests, a spanning tree is a tree. That is, it contains no cycles and if a component has N nodes then the tree has N-1 edges connecting all nodes. <b>Accol</b> is used to specify the costs of the edges. The <b>output</b> consists of the edges in the spanning tree.</p> <h2>EXAMPLES</h2>
<p>Find cheapest set of pipelines connecting all nodes. <br/>
</p>
<pre>v.net.spanningtree input=projected_pipelines output=spanningtree accol=cost
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net,</i> <i>v.net.steiner</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.spanningtree source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
