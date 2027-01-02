---
title: "clmresidue(1)"
name: "clmresidue"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clmresidue/"
description: "clm_residue – extend clustering of subgraph to clustering of graph."
---

<p>clm_residue – extend clustering of subgraph to clustering of graph.</p>
<p>clmresidue is not in actual fact a program. This manual page documents the behaviour and options of the clm program when invoked in mode <i>residue</i>. The options <b>-h</b>, <b>--apropos</b>, <b>--version</b>, <b>-set</b>, <b>--nop</b> are accessible in all <b>clm</b> modes. They are described in the <b>clm</b> manual page.</p> <h2>SYNOPSIS</h2>
<pre><code>clm residue -icl fname (input clustering) -imx fname (input graph) [-rpm fname (residue projection matrix)] [-o fname (output clustering file)]</code></pre><h2>DESCRIPTION</h2><p>The cluster file presumably contains a clustering of a subgraph of the graph G<b> contained by the matrix file, implying that the row domain of</b> <b>that clustering is a subset of the node domain of the graph. </b><b>clm residue</b><b> will</b> <b>compute a simple upwards projection of that clustering, resulting in a</b> <b>clustering of G</b><b>.</b></p> <h2>OPTIONS</h2><p> <br/> <b>-imx</b> fname (<i>input graph</i>) <br/> <br/>
</p>
<p> <br/> <b>-icl</b> fname (<i>input clustering</i>) <br/> <br/>
</p>
<p> <br/> <b>-rpm</b> fname (<i>residue projection matrix</i>) <br/> The name for the file in which the residue projection matrix is stored. It contains for each node and for each cluster in the input clustering the combined weight of the (edges to the) neighbours of that node in that cluster. The default output file name is out.rpm<i>.</i> <br/>
</p>
<p> <br/> <b>-o</b> fname (<i>output clustering file</i>) <br/> The name for the file in which the majority vote projection clustering is stored. Aka the majority vote projection clustering storage file name.</p>
<p>This embodies a very crude approach to distributing the missing nodes in the input clustering onto that same cluster. For each node, the cluster is taken for which the residue projection is the largest (see above). The residue (i.e. the set of missing nodes) is initially viewed as a cluster; the set of nodes for which the projection is largest for the residue itself will form a new cluster, if it is not empty.</p>
<p>By default output is sent to STDOUT. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
