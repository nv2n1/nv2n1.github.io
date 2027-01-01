---
title: "graph1(3)"
name: "graph1"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph1/"
description: "struct::graph_v1 – Create and manipulate directed graph objects"
---

<p>struct::graph_v1 – Create and manipulate directed graph objects</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require struct::graph ?1.2.2?</p><p>graphName option ?arg arg ...?</p><p>graphName destroy</p><p>graphName arc append arc ?-key key? value</p><p>graphName arc delete arc ?arc ...?</p><p>graphName arc exists arc</p><p>graphName arc get arc ?-key key?</p><p>graphName arc getall arc</p><p>graphName arc keys arc</p><p>graphName arc keyexists arc ?-key key?</p><p>graphName arc insert start end ?child?</p><p>graphName arc lappend arc ?-key key? value</p><p>graphName arc set arc ?-key key? ?value?</p><p>graphName arc source arc</p><p>graphName arc target arc</p><p>graphName arc unset arc ?-key key?</p><p>graphName arcs ?-key key? ?-value value? ?-in|-out|-adj|-inner|-embedding nodelist?</p><p>graphName node append node ?-key key? value</p><p>graphName node degree ?-in|-out? node</p><p>graphName node delete node ?node ...?</p><p>graphName node exists node</p><p>graphName node get node ?-key key?</p><p>graphName node getall node</p><p>graphName node keys node</p><p>graphName node keyexists node ?-key key?</p><p>graphName node insert ?child?</p><p>graphName node lappend node ?-key key? value</p><p>graphName node opposite node arc</p><p>graphName node set node ?-key key? ?value?</p><p>graphName node unset node ?-key key?</p><p>graphName nodes ?-key key? ?-value value? ?-in|-out|-adj|-inner|-embedding nodelist?</p><p>graphName get ?-key key?</p><p>graphName getall</p><p>graphName keys</p><p>graphName keyexists ?-key key?</p><p>graphName set ?-key key? ?value?</p><p>graphName swap node1 node2</p><p>graphName unset ?-key key?</p><p>graphName walk node ?-order order? ?-type type? ?-dir direction? -command cmd</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>::struct::graph</b> command creates a new graph object with an associated global Tcl command whose name is <i>graphName</i>. This command may be used to invoke various operations on the graph. It has the following general form:</p>
<dl> 
<dt><b>graphName</b> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl>
<p>A directed graph is a structure containing two collections of elements, called <i>nodes</i> and <i>arcs</i> respectively, together with a relation (&quot;connectivity&quot;) that places a general structure upon the nodes and arcs.</p>
<p>Each arc is connected to two nodes, one of which is called the <i>source</i> and the other the <i>target</i>. This imposes a direction upon the arc, which is said to go from the source to the target. It is allowed that source and target of an arc are the same node. Such an arc is called a <i>loop</i>. Whenever a node is source or target of an arc both are said to be <i>adjacent</i>. This extends into a relation between nodes, i.e. if two nodes are connected through at least one arc they are said to be <i>adjacent</i> too.</p>
<p>Each node can be the source and target for any number of arcs. The former are called the <i>outgoing arcs</i> of the node, the latter the <i>incoming arcs</i> of the node. The number of edges in either set is called the <i>in-</i> resp. the <i>out-degree</i> of the node.</p>
<p>In addition to maintaining the node and arc relationships, this graph implementation allows any number of keyed values to be associated with each node and arc.</p>
<p>The following commands are possible for graph objects:</p>
<dl> 
<dt><i>graphName</i> <b>destroy</b></dt> 
<dd>Destroy the graph, including its storage space and associated command.</dd> 
<dt><i>graphName</i> <b>arc append</b> <i>arc</i> ?-key <i>key</i>? <i>value</i></dt> 
<dd>Appends a <i>value</i> to one of the keyed values associated with an <i>arc</i>. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>arc delete</b> <i>arc</i> ?<i>arc</i> ...?</dt> 
<dd>Remove the specified arcs from the graph.</dd> 
<dt><i>graphName</i> <b>arc exists</b> <i>arc</i></dt> 
<dd>Return true if the specified <i>arc</i> exists in the graph.</dd> 
<dt><i>graphName</i> <b>arc get</b> <i>arc</i> ?-key <i>key</i>?</dt> 
<dd>Return the value associated with the key <i>key</i> for the <i>arc</i>. If no key is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>arc getall</b> <i>arc</i></dt> 
<dd>Returns a serialized list of key/value pairs (suitable for use with [<b>array set</b>]) for the <i>arc</i>.</dd> 
<dt><i>graphName</i> <b>arc keys</b> <i>arc</i></dt> 
<dd>Returns a list of keys for the <i>arc</i>.</dd> 
<dt><i>graphName</i> <b>arc keyexists</b> <i>arc</i> ?-key <i>key</i>?</dt> 
<dd>Return true if the specified <i>key</i> exists for the <i>arc</i>. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>arc insert</b> <i>start</i> <i>end</i> ?<i>child</i>?</dt> 
<dd>Insert an arc named <i>child</i> into the graph beginning at the node <i>start</i> and ending at the node <i>end</i>. If the name of the new arc is not specified the system will generate a unique name of the form <i>arc</i><i>x</i>.</dd> 
<dt><i>graphName</i> <b>arc lappend</b> <i>arc</i> ?-key <i>key</i>? <i>value</i></dt> 
<dd>Appends a <i>value</i> (as a list) to one of the keyed values associated with an <i>arc</i>. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>arc set</b> <i>arc</i> ?-key <i>key</i>? ?<i>value</i>?</dt> 
<dd>Set or get one of the keyed values associated with an arc. If no key is specified, the key <b>data</b> is assumed. Each arc that is added to a graph has the empty string assigned to the key <b>data</b> automatically. An arc may have any number of keyed values associated with it. If <i>value</i> is not specified, this command returns the current value assigned to the key; if <i>value</i> is specified, this command assigns that value to the key.</dd> 
<dt><i>graphName</i> <b>arc source</b> <i>arc</i></dt> 
<dd>Return the node the given <i>arc</i> begins at.</dd> 
<dt><i>graphName</i> <b>arc target</b> <i>arc</i></dt> 
<dd>Return the node the given <i>arc</i> ends at.</dd> 
<dt><i>graphName</i> <b>arc unset</b> <i>arc</i> ?-key <i>key</i>?</dt> 
<dd>Remove a keyed value from the arc <i>arc</i>. If no key is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>arcs</b> ?-key <i>key</i>? ?-value <i>value</i>? ?-in|-out|-adj|-inner|-embedding <i>nodelist</i>?</dt> 
<dd>Return a list of arcs in the graph. If no restriction is specified a list containing all arcs is returned. Restrictions can limit the list of returned arcs based on the nodes that are connected by the arc, on the keyed values associated with the arc, or both. The restrictions that involve connected nodes have a list of nodes as argument, specified after the name of the restriction itself.</dd>
</dl> <dl> 
<dt><b>-in</b></dt> 
<dd>Return a list of all arcs whose target is one of the nodes in the <i>nodelist</i>.</dd> 
<dt><b>-out</b></dt> 
<dd>Return a list of all arcs whose source is one of the nodes in the <i>nodelist</i>.</dd> 
<dt><b>-adj</b></dt> 
<dd>Return a list of all arcs adjacent to at least one of the nodes in the <i>nodelist</i>. This is the union of the nodes returned by <b>-in</b> and <b>-out</b>.</dd> 
<dt><b>-inner</b></dt> 
<dd>Return a list of all arcs adjacent to two of the nodes in the <i>nodelist</i>. This is the set of arcs in the subgraph spawned by the specified nodes.</dd> 
<dt><b>-embedding</b></dt> 
<dd>Return a list of all arcs adjacent to exactly one of the nodes in the <i>nodelist</i>. This is the set of arcs connecting the subgraph spawned by the specified nodes to the rest of the graph.</dd> 
<dt><b>-key</b> <i>key</i></dt> 
<dd>Limit the list of arcs that are returned to those arcs that have an associated key <i>key</i>.</dd> 
<dt><b>-value</b> <i>value</i></dt> 
<dd>This restriction can only be used in combination with <b>-key</b>. It limits the list of arcs that are returned to those arcs whose associated key <i>key</i> has the value <i>value</i>.</dd>
</dl> <p>The restrictions imposed by either <b>-in</b>, <b>-out</b>, <b>-adj</b>, <b>-inner</b>, or <b>-embedded</b> are applied first. Specifying more than one of them is illegal. At last the restrictions set via <b>-key</b> (and <b>-value</b>) are applied. Specifying more than one <b>-key</b> (and <b>-value</b>) is illegal.</p>
<dl> 
<dt><i>graphName</i> <b>node append</b> <i>node</i> ?-key <i>key</i>? <i>value</i></dt> 
<dd>Appends a <i>value</i> to one of the keyed values associated with an <i>node</i>. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>node degree</b> ?-in|-out? <i>node</i></dt> 
<dd>Return the number of arcs adjacent to the specified <i>node</i>. If one of the restrictions <b>-in</b> or <b>-out</b> is given only the incoming resp. outgoing arcs are counted.</dd> 
<dt><i>graphName</i> <b>node delete</b> <i>node</i> ?<i>node</i> ...?</dt> 
<dd>Remove the specified nodes from the graph. All of the nodes' arcs will be removed as well to prevent unconnected arcs.</dd> 
<dt><i>graphName</i> <b>node exists</b> <i>node</i></dt> 
<dd>Return true if the specified <i>node</i> exists in the graph.</dd> 
<dt><i>graphName</i> <b>node get</b> <i>node</i> ?-key <i>key</i>?</dt> 
<dd>Return the value associated with the key <i>key</i> for the <i>node</i>. If no key is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>node getall</b> <i>node</i></dt> 
<dd>Returns a serialized list of key/value pairs (suitable for use with [<b>array set</b>]) for the <i>node</i>.</dd> 
<dt><i>graphName</i> <b>node keys</b> <i>node</i></dt> 
<dd>Returns a list of keys for the <i>node</i>.</dd> 
<dt><i>graphName</i> <b>node keyexists</b> <i>node</i> ?-key <i>key</i>?</dt> 
<dd>Return true if the specified <i>key</i> exists for the <i>node</i>. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>node insert</b> ?<i>child</i>?</dt> 
<dd>Insert a node named <i>child</i> into the graph. The nodes has no arcs connected to it. If the name of the new child is not specified the system will generate a unique name of the form <i>node</i><i>x</i>.</dd> 
<dt><i>graphName</i> <b>node lappend</b> <i>node</i> ?-key <i>key</i>? <i>value</i></dt> 
<dd>Appends a <i>value</i> (as a list) to one of the keyed values associated with an <i>node</i>. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>node opposite</b> <i>node</i> <i>arc</i></dt> 
<dd>Return the node at the other end of the specified <i>arc</i>, which has to be adjacent to the given <i>node</i>.</dd> 
<dt><i>graphName</i> <b>node set</b> <i>node</i> ?-key <i>key</i>? ?<i>value</i>?</dt> 
<dd>Set or get one of the keyed values associated with a node. If no key is specified, the key <b>data</b> is assumed. Each node that is added to a graph has the empty string assigned to the key <b>data</b> automatically. A node may have any number of keyed values associated with it. If <i>value</i> is not specified, this command returns the current value assigned to the key; if <i>value</i> is specified, this command assigns that value to the key.</dd> 
<dt><i>graphName</i> <b>node unset</b> <i>node</i> ?-key <i>key</i>?</dt> 
<dd>Remove a keyed value from the node <i>node</i>. If no key is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>nodes</b> ?-key <i>key</i>? ?-value <i>value</i>? ?-in|-out|-adj|-inner|-embedding <i>nodelist</i>?</dt> 
<dd>Return a list of nodes in the graph. Restrictions can limit the list of returned nodes based on neighboring nodes, or based on the keyed values associated with the node. The restrictions that involve neighboring nodes have a list of nodes as argument, specified after the name of the restriction itself. <p>The possible restrictions are the same as for method <b>arcs</b>. The set of nodes to return is computed as the union of all source and target nodes for all the arcs satisfying the restriction as defined for <b>arcs</b>.</p> </dd> 
<dt><i>graphName</i> <b>get</b> ?-key <i>key</i>?</dt> 
<dd>Return the value associated with the key <i>key</i> for the graph. If no key is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>getall</b></dt> 
<dd>Returns a serialized list of key/value pairs (suitable for use with [<b>array set</b>]) for the whole graph.</dd> 
<dt><i>graphName</i> <b>keys</b></dt> 
<dd>Returns a list of keys for the whole graph.</dd> 
<dt><i>graphName</i> <b>keyexists</b> ?-key <i>key</i>?</dt> 
<dd>Return true if the specified <i>key</i> exists for the whole graph. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>set</b> ?-key <i>key</i>? ?<i>value</i>?</dt> 
<dd>Set or get one of the keyed values associated with a graph. If no key is specified, the key <b>data</b> is assumed. Each graph has the empty string assigned to the key <b>data</b> automatically. A graph may have any number of keyed values associated with it. If <i>value</i> is not specified, this command returns the current value assigned to the key; if <i>value</i> is specified, this command assigns that value to the key.</dd> 
<dt><i>graphName</i> <b>swap</b> <i>node1</i> <i>node2</i></dt> 
<dd>Swap the position of <i>node1</i> and <i>node2</i> in the graph.</dd> 
<dt><i>graphName</i> <b>unset</b> ?-key <i>key</i>?</dt> 
<dd>Remove a keyed value from the graph. If no key is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>graphName</i> <b>walk</b> <i>node</i> ?-order <i>order</i>? ?-type <i>type</i>? ?-dir <i>direction</i>? -command <i>cmd</i></dt> 
<dd>Perform a breadth-first or depth-first walk of the graph starting at the node <i>node</i> going in either the direction of outgoing or opposite to the incoming arcs. <p>The type of walk, breadth-first or depth-first, is determined by the value of <i>type</i>; <b>bfs</b> indicates breadth-first, <b>dfs</b> indicates depth-first. Depth-first is the default.</p> <p>The order of the walk, pre-order, post-order or both-order is determined by the value of <i>order</i>; <b>pre</b> indicates pre-order, <b>post</b> indicates post-order, <b>both</b> indicates both-order. Pre-order is the default. Pre-order walking means that a node is visited before any of its neighbors (as defined by the <i>direction</i>, see below). Post-order walking means that a parent is visited after any of its neighbors. Both-order walking means that a node is visited before <i>and</i> after any of its neighbors. The combination of a bread-first walk with post- or both-order is illegal.</p> <p>The direction of the walk is determined by the value of <i>dir</i>; <b>backward</b> indicates the direction opposite to the incoming arcs, <b>forward</b> indicates the direction of the outgoing arcs.</p> <p>As the walk progresses, the command <i>cmd</i> will be evaluated at each node, with the mode of the call (<b>enter</b> or <b>leave</b>) and values <i>graphName</i> and the name of the current node appended. For a pre-order walk, all nodes are <b>enter</b>ed, for a post-order all nodes are left. In a both-order walk the first visit of a node <b>enter</b>s it, the second visit <b>leave</b>s it.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>struct :: graph</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>cgraph, graph</p> <h2>CATEGORY</h2>
<p>Data structures</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
