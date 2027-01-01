---
title: "v.net.centrality(1)"
name: "v-net-centrality"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-centrality/"
description: "v.net.centrality – Computes degree, centrality, betweeness, closeness and eigenvector centrality measures in the network."
---

<p><i></i><b>v.net.centrality</b> - Computes degree, centrality, betweeness, closeness and eigenvector centrality measures in the network.</p> <h2>KEYWORDS</h2>
<p>vector, network, centrality measures</p> <h2>SYNOPSIS</h2>
<p>v.net.centrality v.net.centrality --help v.net.centrality [-ga] input=name [arc_layer=string] [node_layer=string] output=name [cats=range] [where=sql_query] [arc_column=name] [arc_backward_column=name] [node_column=string] [degree=name] [closeness=name] [betweenness=name] [eigenvector=name] [iterations=integer] [error=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Use geodesic calculation for longitude-latitude projects</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>arc_column</b>=<i>name</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>name</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>string</i></dt> 
<dd>Node cost column (number)</dd> 
<dt><b>degree</b>=<i>name</i></dt> 
<dd>Name of degree centrality column</dd> 
<dt><b>closeness</b>=<i>name</i></dt> 
<dd>Name of closeness centrality column</dd> 
<dt><b>betweenness</b>=<i>name</i></dt> 
<dd>Name of betweenness centrality column</dd> 
<dt><b>eigenvector</b>=<i>name</i></dt> 
<dd>Name of eigenvector centrality column</dd> 
<dt><b>iterations</b>=<i>integer</i></dt> 
<dd>Maximum number of iterations to compute eigenvector centrality <br/> Default: <i>1000</i></dd> 
<dt><b>error</b>=<i>float</i></dt> 
<dd>Cumulative error tolerance for eigenvector centrality <br/> Default: <i>0.1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.centrality</i> computes degree, closeness, betweenness and eigenvector centrality measures.</p> <h2>NOTES</h2>
<p>The module computes various centrality measures for each node and stores them in the given columns of an attribute table, which is created and linked to the output map. For the description of these, please check the following wikipedia article. If the column name is not given for a measure then that measure is not computed. If <b>-a</b> flag is set then points are added on nodes without points. Also, the points for which the output is computed can be specified by <b>cats</b>, <b>layer</b> and <b>where</b> parameters. However, if any of these parameters is present then <b>-a</b> flag is ignored and no new points are added. <br/> Betweenness measure is not normalised. In order to get the normalised values (between 0 and 1), each number needs to be divided by <i>N</i> <i>choose 2=N*(N-1)/2</i> where N is the number of nodes in the connected component. Computation of eigenvector measure terminates if the given number of iterations is reached or the cumulative <i></i> <i>squared</i> error between the successive iterations is less than <b></b> <b>error</b>.</p> <h2>EXAMPLES</h2>
<p>Compute closeness and betweenness centrality measures for each node and produce a map containing not only points already present in the input map but a map with point on every node. <br/>
</p>
<pre>v.net.centrality input=roads output=roads_cent closeness=closeness \
      betweenness=betweenness -a
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net,</i> <i>v.generalize</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.centrality source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
