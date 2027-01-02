---
title: "gv(3)"
name: "gv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gv/"
description: "gv_tcl – graph manipulation in tcl"
---

<p>gv_tcl – graph manipulation in tcl</p>
 <h2>SYNOPSIS</h2>
<pre><code>#!/usr/bin/tclsh
package require gv</code></pre><h2>USAGE</h2>
<p>Requires tcl8.3 or later.</p>
 <h2>INTRODUCTION</h2>
<p><b>gv_tcl</b> is a dynamically loaded extension for <b>tcl</b> that provides access to the graph facilities of <b>graphviz.</b></p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>New graphs</b></dt> 
<dd></dd> 
<dt>New empty graph</dt> 
<dd><i>&lt;graph_handle&gt;</i> <b>gv::graph</b> <i>&lt;name&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::digraph</b> <i>&lt;name&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::strictgraph</b> <i>&lt;name&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::strictdigraph</b> <i>&lt;name&gt;</i></dd> 
<dt>New graph from a dot-syntax string or file</dt> 
<dd><i>&lt;graph_handle&gt;</i> <b>gv::readstring</b> <i>&lt;string&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::read</b> <i>&lt;string&gt; filename</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::read</b> <i>&lt;channel&gt;</i></dd> 
<dt>Add new subgraph to existing graph</dt> 
<dd><i>&lt;graph_handle&gt;</i> <b>gv::graph</b> <i>&lt;graph_handle&gt; &lt;name&gt;</i></dd> 
<dt><b>New nodes</b></dt> 
<dd></dd> 
<dt>Add new node to existing graph</dt> 
<dd><i>&lt;node_handle&gt;</i> <b>gv::node</b> <i>&lt;graph_handle&gt; &lt;name&gt;</i></dd> 
<dt><b>New edges</b></dt> 
<dd></dd> 
<dt>Add new edge between existing nodes</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::edge</b> <i>&lt;tail_node_handle&gt; &lt;head_node_handle&gt;</i></dd> 
<dt>Add a new edge between an existing tail node, and a named head node which will be induced in the graph if it doesn't already exist</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::edge</b> <i>&lt;tail_node_handle&gt; &lt;head_name&gt;</i></dd> 
<dt>Add a new edge between an existing head node, and a named tail node which will be induced in the graph if it doesn't already exist</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::edge</b> <i>&lt;tail_name&gt; &lt;head_node_handle&gt;</i></dd> 
<dt>Add a new edge between named tail and head nodes which will be induced in the graph if they don't already exist</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::edge</b> <i>&lt;graph_handle&gt; &lt;tail_name&gt; &lt;head_name&gt;</i></dd> 
<dt><b>Setting attribute values</b></dt> 
<dd></dd> 
<dt>Set value of named attribute of graph/node/edge - creating attribute if necessary</dt> 
<dd><i>&lt;string&gt;</i> <b>gv::setv</b> <i>&lt;graph_handle&gt; &lt;attr_name&gt; &lt;attr_value&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::setv</b> <i>&lt;node_handle&gt; &lt;attr_name&gt; &lt;attr_value&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::setv</b> <i>&lt;edge_handle&gt; &lt;attr_name&gt; &lt;attr_value&gt;</i></dd> 
<dt>Set value of existing attribute of graph/node/edge (using attribute handle)</dt> 
<dd><i>&lt;string&gt;</i> <b>gv::setv</b> <i>&lt;graph_handle&gt; &lt;attr_handle&gt; &lt;attr_value&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::setv</b> <i>&lt;node_handle&gt; &lt;attr_handle&gt; &lt;attr_value&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::setv</b> <i>&lt;edge_handle&gt; &lt;attr_handle&gt; &lt;attr_value&gt;</i></dd> 
<dt><b>Getting attribute values</b></dt> 
<dd></dd> 
<dt>Get value of named attribute of graph/node/edge</dt> 
<dd><i>&lt;string&gt;</i> <b>gv::getv</b> <i>&lt;graph_handle&gt; &lt;attr_name&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::getv</b> <i>&lt;node_handle&gt; &lt;attr_name&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::getv</b> <i>&lt;edge_handle&gt; &lt;attr_name&gt;</i></dd> 
<dt>Get value of attribute of graph/node/edge (using attribute handle)</dt> 
<dd><i>&lt;string&gt;</i> <b>gv::getv</b> <i>&lt;graph_handle&gt; &lt;attr_handle&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::getv</b> <i>&lt;node_handle&gt; &lt;attr_handle&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::getv</b> <i>&lt;edge_handle&gt; &lt;attr_handle&gt;</i></dd> 
<dt><b>Obtain names from handles</b></dt> 
<dd><i>&lt;string&gt;</i> <b>gv::nameof</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::nameof</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;string&gt;</i> <b>gv::nameof</b> <i>&lt;attr_handle&gt;</i></dd> 
<dt><b>Find handles from names</b></dt> 
<dd><i>&lt;graph_handle&gt;</i> <b>gv::findsubg</b> <i>&lt;graph_handle&gt; &lt;name&gt;</i> <br/> <i>&lt;node_handle&gt;</i> <b>gv::findnode</b> <i>&lt;graph_handle&gt; &lt;name&gt;</i> <br/> <i>&lt;edge_handle&gt;</i> <b>gv::findedge</b> <i>&lt;tail_node_handle&gt; &lt;head_node_handle&gt;</i> <br/> <i>&lt;attr_handle&gt;</i> <b>gv::findattr</b> <i>&lt;graph_handle&gt; &lt;name&gt;</i> <br/> <i>&lt;attr_handle&gt;</i> <b>gv::findattr</b> <i>&lt;node_handle&gt; &lt;name&gt;</i> <br/> <i>&lt;attr_handle&gt;</i> <b>gv::findattr</b> <i>&lt;edge_handle&gt; &lt;name&gt;</i></dd> 
<dt><b>Misc graph navigators returning handles</b></dt> 
<dd><i>&lt;node_handle&gt;</i> <b>gv::headof</b> <i>&lt;edge_handle&gt;</i> <br/> <i>&lt;node_handle&gt;</i> <b>gv::tailof</b> <i>&lt;edge_handle&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::graphof</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::graphof</b> <i>&lt;edge_handle&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::graphof</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::rootof</b> <i>&lt;graph_handle&gt;</i></dd> 
<dt><b>Obtain handles of proto node/edge for setting default attribute values</b></dt> 
<dd><i>&lt;node_handle&gt;</i> <b>gv::protonode</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;edge_handle&gt;</i> <b>gv::protoedge</b> <i>&lt;graph_handle&gt;</i></dd> 
<dt><b>Iterators</b></dt> 
<dd></dd> 
<dt>Iteration termination tests</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::ok</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;boolean_string&gt;</i> <b>gv::ok</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;boolean_string&gt;</i> <b>gv::ok</b> <i>&lt;edge_handle&gt;</i> <br/> <i>&lt;boolean_string&gt;</i> <b>gv::ok</b> <i>&lt;attr_handle&gt;</i></dd> 
<dt>Iterate over subgraphs of a graph</dt> 
<dd><i>&lt;graph_handle&gt;</i> <b>gv::firstsubg</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::nextsubg</b> <i>&lt;graph_handle&gt; &lt;subgraph_handle&gt;</i></dd> 
<dt>Iterate over supergraphs of a graph (obscure and rarely useful)</dt> 
<dd><i>&lt;graph_handle&gt;</i> <b>gv::firstsupg</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;graph_handle&gt;</i> <b>gv::nextsupg</b> <i>&lt;graph_handle&gt; &lt;subgraph_handle&gt;</i></dd> 
<dt>Iterate over edges of a graph</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::firstedge</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;edge_handle&gt;</i> <b>gv::nextedge</b> <i>&lt;graph_handle&gt; &lt;edge_handle&gt;</i></dd> 
<dt>Iterate over outedges of a graph</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::firstout</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;edge_handle&gt;</i> <b>gv::nextout</b> <i>&lt;graph_handle&gt; &lt;edge_handle&gt;</i></dd> 
<dt>Iterate over edges of a node</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::firstedge</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;edge_handle&gt;</i> <b>gv::nextedge</b> <i>&lt;node_handle&gt; &lt;edge_handle&gt;</i></dd> 
<dt>Iterate over out-edges of a node</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::firstout</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;edge_handle&gt;</i> <b>gv::nextout</b> <i>&lt;node_handle&gt; &lt;edge_handle&gt;</i></dd> 
<dt>Iterate over head nodes reachable from out-edges of a node</dt> 
<dd><i>&lt;node_handle&gt;</i> <b>gv::firsthead</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;node_handle&gt;</i> <b>gv::nexthead</b> <i>&lt;node_handle&gt; &lt;head_node_handle&gt;</i></dd> 
<dt>Iterate over in-edges of a graph</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::firstin</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;edge_handle&gt;</i> <b>gv::nextin</b> <i>&lt;node_handle&gt; &lt;edge_handle&gt;</i></dd> 
<dt>Iterate over in-edges of a node</dt> 
<dd><i>&lt;edge_handle&gt;</i> <b>gv::firstin</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;edge_handle&gt;</i> <b>gv::nextin</b> <i>&lt;graph_handle&gt; &lt;edge_handle&gt;</i></dd> 
<dt>Iterate over tail nodes reachable from in-edges of a node</dt> 
<dd><i>&lt;node_handle&gt;</i> <b>gv::firsttail</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;node_handle&gt;</i> <b>gv::nexttail</b> <i>&lt;node_handle&gt; &lt;tail_node_handle&gt;</i></dd> 
<dt>Iterate over nodes of a graph</dt> 
<dd><i>&lt;node_handle&gt;</i> <b>gv::firstnode</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;node_handle&gt;</i> <b>gv::nextnode</b> <i>&lt;graph_handle&gt; &lt;node_handle&gt;</i></dd> 
<dt>Iterate over nodes of an edge</dt> 
<dd><i>&lt;node_handle&gt;</i> <b>gv::firstnode</b> <i>&lt;edge_handle&gt;</i> <br/> <i>&lt;node_handle&gt;</i> <b>gv::nextnode</b> <i>&lt;edge_handle&gt; &lt;node_handle&gt;</i></dd> 
<dt>Iterate over attributes of a graph</dt> 
<dd><i>&lt;attr_handle&gt;</i> <b>gv::firstattr</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;attr_handle&gt;</i> <b>gv::nextattr</b> <i>&lt;graph_handle&gt; &lt;attr_handle&gt;</i></dd> 
<dt>Iterate over attributes of an edge</dt> 
<dd><i>&lt;attr_handle&gt;</i> <b>gv::firstattr</b> <i>&lt;edge_handle&gt;</i> <br/> <i>&lt;attr_handle&gt;</i> <b>gv::nextattr</b> <i>&lt;edge_handle&gt; &lt;attr_handle&gt;</i></dd> 
<dt>Iterate over attributes of a node</dt> 
<dd><i>&lt;attr_handle&gt;</i> <b>gv::firstattr</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;attr_handle&gt;</i> <b>gv::nextattr</b> <i>&lt;node_handle&gt; &lt;attr_handle&gt;</i></dd> 
<dt><b>Remove graph objects</b></dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::rm</b> <i>&lt;graph_handle&gt;</i> <br/> <i>&lt;boolean_string&gt;</i> <b>gv::rm</b> <i>&lt;node_handle&gt;</i> <br/> <i>&lt;boolean_string&gt;</i> <b>gv::rm</b> <i>&lt;edge_handle&gt;</i></dd> 
<dt><b>Layout</b></dt> 
<dd></dd> 
<dt>Annotate a graph with layout attributes and values using a specific layout engine</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::layout</b> <i>&lt;graph_handle&gt; &lt;string&gt; engine</i></dd> 
<dt><b>Render</b></dt> 
<dd></dd> 
<dt>Render a layout into attributes of the graph</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::render</b> <i>&lt;graph_handle&gt;</i></dd> 
<dt>Render a layout to stdout</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::render</b> <i>&lt;graph_handle&gt; &lt;string&gt; format</i></dd> 
<dt>Render to an open file</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::render</b> <i>&lt;graph_handle&gt; &lt;string&gt; format &lt;channel&gt; fout</i></dd> 
<dt>Render a layout to an unopened file by name</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::render</b> <i>&lt;graph_handle&gt; &lt;string&gt; format &lt;string&gt; filename</i></dd> 
<dt>Render to a string result</dt> 
<dd><i>&lt;string&gt;</i> <b>gv::renderresult</b> <i>&lt;graph_handle&gt; ing &lt;string&gt; format</i> <br/> <b>gv::renderresult</b> <i>&lt;graph_handle&gt; &lt;string&gt; format &lt;string&gt; outdata</i></dd> 
<dt>Render to an open channel</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::renderchannel</b> <i>&lt;graph_handle&gt; &lt;string&gt; format &lt;string&gt; channelname</i></dd> 
<dt>Render a layout to a malloc'ed string, to be free'd by the caller</dt> 
<dd></dd> 
<dt>(deprecated - too easy to leak memory)</dt> 
<dd></dd> 
<dt>(still needed for &quot;eval [gv::renderdata $G tk]&quot; )</dt> 
<dd><i>&lt;string&gt;</i> <b>gv::renderdata</b> <i>&lt;graph_handle&gt; &lt;string&gt; format</i></dd> 
<dt>Writing graph back to file</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::write</b> <i>&lt;graph_handle&gt; &lt;string&gt; filename</i> <br/> <i>&lt;boolean_string&gt;</i> <b>gv::write</b> <i>&lt;graph_handle&gt; &lt;channel&gt;</i></dd> 
<dt>Graph transformation tools</dt> 
<dd><i>&lt;boolean_string&gt;</i> <b>gv::tred</b> <i>&lt;graph_handle&gt;</i>  </dd>
</dl> <h2>KEYWORDS</h2>
<p>graph, dot, neato, fdp, circo, twopi, tcl.</p>
