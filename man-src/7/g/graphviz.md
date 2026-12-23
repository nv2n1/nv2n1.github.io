---
title: "graphviz(7)"
name: "graphviz"
section: "7"
letter: "g"
url: "/docs/linux/man/7-graphviz/"
description: "graphviz – rich set of graph drawing tools"
---

<p>graphviz – rich set of graph drawing tools</p>
 <h2>SYNOPSIS</h2>
<pre><code>This manpage has been written to fulfil the need of a centralized
    documentation presenting all available tools in the graphviz package.</code></pre><h2>AVAILABLE TOOLS</h2> <h3>Graph layout programs</h3>
<dl> 
<dt><b>dot</b></dt> 
<dd>filter for hierarchical layouts of graphs</dd> 
<dt><b>neato</b></dt> 
<dd>filter for symmetric layouts of graphs</dd> 
<dt><b>twopi</b></dt> 
<dd>filter for radial layouts of graphs</dd> 
<dt><b>circo</b></dt> 
<dd>filter for circular layout of graphs</dd> 
<dt><b>fdp</b></dt> 
<dd>filter for symmetric layouts of graphs</dd>
</dl>
<p>All of the filters work with either directed or undirected graphs, though <b>dot</b> is typically used for directed graphs and <b>neato</b> for undirected graphs.</p> <h3>Graph layout enhancement</h3>
<dl> 
<dt><b>gvcolor</b></dt> 
<dd>flow colors through a ranked digraph</dd> 
<dt><b>unflatten</b></dt> 
<dd>adjust directed graphs to improve layout aspect ratio</dd> 
<dt><b>gvpack</b></dt> 
<dd>merge and pack disjoint graphs  </dd>
</dl> <h3>Graph information and transformation</h3>
<dl> 
<dt><b>gc</b></dt> 
<dd>count graph components</dd> 
<dt><b>acyclic</b></dt> 
<dd>make directed graph acyclic</dd> 
<dt><b>nop</b></dt> 
<dd>pretty-print graph file</dd> 
<dt><b>ccomps</b></dt> 
<dd>connected components filter for graphs</dd> 
<dt><b>sccmap</b></dt> 
<dd>extract strongly connected components of directed graphs</dd> 
<dt><b>tred</b></dt> 
<dd>transitive reduction filter for directed graphs</dd> 
<dt><b>dijkstra</b></dt> 
<dd>single-source distance filter</dd> 
<dt><b>bcomps</b></dt> 
<dd>biconnected components filter for graphs</dd> 
<dt><b>gvpr</b></dt> 
<dd>graph pattern scanning and processing language</dd> 
<dt><b>prune</b></dt> 
<dd>prune directed graphs  </dd>
</dl> <h3>Other</h3>
<dl> 
<dt><b>gxl2dot, dot2gxl</b></dt> 
<dd>GXL-DOT converters  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; in november 2006, based on an initial documentation effort by Joachim Berdal Haga &lt;jbh@lupus.ig3.net&gt;. It can be distributed under the same terms as the graphviz package.</p>
