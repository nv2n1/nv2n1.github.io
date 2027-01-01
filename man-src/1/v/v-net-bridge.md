---
title: "v.net.bridge(1)"
name: "v-net-bridge"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-bridge/"
description: "v.net.bridge – Computes bridges and articulation points in the network."
---

<p><i></i><b>v.net.bridge</b> - Computes bridges and articulation points in the network.</p> <h2>KEYWORDS</h2>
<p>vector, network, articulation points</p> <h2>SYNOPSIS</h2>
<p>v.net.bridge v.net.bridge --help v.net.bridge input=name output=name [arc_layer=string] [node_layer=string] [arc_column=name] [arc_backward_column=name] [node_column=string] method=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>arc_backward_column</b>=<i>name</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>string</i></dt> 
<dd>Node cost column (number)</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Feature type <br/> Options: <i>bridge, articulation</i> <br/> <b>bridge</b>: Finds bridges <br/> <b>articulation</b>: Finds articulation points</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.bridge</i> finds bridges and articulation points in a network.</p> <h2>NOTES</h2>
<p>Bridge in a network is an edge/line whose removal would disconnect the (sub-)network. A node is an articulation point if its removal would disconnect the (sub-)network. For more information and formal definitions check the wikipedia entries: bridge and articulation point.</p>
<p>The output of the module contains the selected features. For <b>method=bridge</b>, lines corresponding to bridges are copied from the input map to the output map. On the other hand, for <b>method=articulation</b>, points are created on the positions of articulation points.</p>
<p>In GRASS, <i>line</i> is not always a single line segment. It might be, and often is, a sequence of line segments between two intersections. Also, articulation point is a standard graph theoretic terminology which is slightly misleading in GRASS. An articulation point in graph theory is an articulation <i>node</i> in GRASS terminology.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net,</i> <i>v.category</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.bridge source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
