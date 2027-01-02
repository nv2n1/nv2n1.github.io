---
title: "rte_graph_model_mcore_dispatch_core_unbind(3)"
name: "rte_graph_model_mcore_dispatch_core_unbind"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_model_mcore_dispatch_core_unbind/"
description: "rte_graph.h"
---

<p>rte_graph.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_graph_param struct rte_graph_cluster_stats_param struct rte_graph_cluster_node_stats struct rte_node_xstats struct rte_node_register</p><h3>Macros</h3><pre><code>#define RTE_GRAPH_NAMESIZE 64
#define RTE_NODE_NAMESIZE 64
#define RTE_NODE_XSTAT_DESC_SIZE 64
#define RTE_GRAPH_PCAP_FILE_SZ 64
#define RTE_GRAPH_OFF_INVALID UINT32_MAX
#define RTE_NODE_ID_INVALID UINT32_MAX
#define RTE_EDGE_ID_INVALID UINT16_MAX
#define RTE_GRAPH_ID_INVALID UINT16_MAX
#define RTE_GRAPH_FENCE 0xdeadbeef12345678ULL
#define rte_graph_foreach_node(count, off, graph, node)
#define RTE_NODE_SOURCE_F (1ULL &lt;&lt; 0)
#define RTE_NODE_REGISTER(node)</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t rte_graph_off_t
typedef uint32_t rte_node_t
typedef uint16_t rte_edge_t
typedef uint16_t rte_graph_t
typedef uint16_t(* rte_node_process_t) (struct rte_graph *graph, struct rte_node *node, void **objs, uint16_t nb_objs)
typedef int(* rte_node_init_t) (const struct rte_graph *graph, struct rte_node *node)
typedef void(* rte_node_fini_t) (const struct rte_graph *graph, struct rte_node *node)
typedef int(* rte_graph_cluster_stats_cb_t) (bool is_first, bool is_last, void *cookie, const struct rte_graph_cluster_node_stats *stats)
typedef void(* packets_enqueued_cb) (struct rte_graph *graph, uint64_t cb_priv)</code></pre><h3>Functions</h3><pre><code>rte_graph_t rte_graph_create (const char *name, struct rte_graph_param *prm)
int rte_graph_destroy (rte_graph_t id)
rte_graph_t rte_graph_clone (rte_graph_t id, const char *name, struct rte_graph_param *prm)
rte_graph_t rte_graph_from_name (const char *name)
char * rte_graph_id_to_name (rte_graph_t id)
int rte_graph_export (const char *name, FILE *f)
int rte_graph_model_mcore_dispatch_core_bind (rte_graph_t id, int lcore)
void rte_graph_model_mcore_dispatch_core_unbind (rte_graph_t id)
struct rte_graph * rte_graph_lookup (const char *name)
rte_graph_t rte_graph_max_count (void)
void rte_graph_dump (FILE *f, rte_graph_t id)
void rte_graph_list_dump (FILE *f)
void rte_graph_obj_dump (FILE *f, struct rte_graph *graph, bool all)
struct rte_node * rte_graph_node_get (rte_graph_t graph_id, rte_node_t node_id)
struct rte_node * rte_graph_node_get_by_name (const char *graph, const char *name)
struct rte_graph_cluster_stats * rte_graph_cluster_stats_create (const struct rte_graph_cluster_stats_param *prm)
void rte_graph_cluster_stats_destroy (struct rte_graph_cluster_stats *stat)
void rte_graph_cluster_stats_get (struct rte_graph_cluster_stats *stat, bool skip_cb)
void rte_graph_cluster_stats_reset (struct rte_graph_cluster_stats *stat)
rte_node_t __rte_node_register (const struct rte_node_register *node)
rte_node_t rte_node_clone (rte_node_t id, const char *name)
rte_node_t rte_node_from_name (const char *name)
char * rte_node_id_to_name (rte_node_t id)
rte_edge_t rte_node_edge_count (rte_node_t id)
rte_edge_t rte_node_edge_update (rte_node_t id, rte_edge_t from, const char **next_nodes, uint16_t nb_edges)
rte_edge_t rte_node_edge_shrink (rte_node_t id, rte_edge_t size)
rte_node_t rte_node_edge_get (rte_node_t id, char *next_nodes[])
rte_node_t rte_node_max_count (void)
void rte_node_dump (FILE *f, rte_node_t id)
void rte_node_list_dump (FILE *f)
static __rte_always_inline int rte_node_is_invalid (rte_node_t id)
__rte_experimental int rte_node_free (rte_node_t id)
static __rte_always_inline int rte_edge_is_invalid (rte_edge_t id)
static __rte_always_inline int rte_graph_is_invalid (rte_graph_t id)
static __rte_always_inline int rte_graph_has_stats_feature (void)</code></pre><h2>Detailed Description</h2>
<p>Graph architecture abstracts the data processing functions as &quot;node&quot; and &quot;link&quot; them together to create a complex &quot;graph&quot; to enable reusable/modular data processing functions.</p>

<p>This API enables graph framework operations such as create, lookup, dump and destroy on graph and node operations such as clone, edge update, and edge shrink, etc. The API also allows to create the stats cluster to monitor per graph and per node stats.</p>
<p>Definition in file <b>rte_graph.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_GRAPH_NAMESIZE 64</h3>
<p>Max length of graph name.</p>
<p>Definition at line <b>31</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_NODE_NAMESIZE 64</h3>
<p>Max length of node name.</p>
<p>Definition at line <b>32</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_NODE_XSTAT_DESC_SIZE 64</h3>
<p>Max length of node xstat description.</p>
<p>Definition at line <b>33</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_GRAPH_PCAP_FILE_SZ 64</h3>
<p>Max length of pcap file name.</p>
<p>Definition at line <b>34</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_GRAPH_OFF_INVALID UINT32_MAX</h3>
<p>Invalid graph offset.</p>
<p>Definition at line <b>35</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_NODE_ID_INVALID UINT32_MAX</h3>
<p>Invalid node id.</p>
<p>Definition at line <b>36</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_EDGE_ID_INVALID UINT16_MAX</h3>
<p>Invalid edge id.</p>
<p>Definition at line <b>37</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_GRAPH_ID_INVALID UINT16_MAX</h3>
<p>Invalid graph id.</p>
<p>Definition at line <b>38</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_GRAPH_FENCE 0xdeadbeef12345678ULL</h3>
<p>Graph fence data.</p>
<p>Definition at line <b>39</b> of file <b>rte_graph.h</b>.</p> <h3>#define rte_graph_foreach_node( count, off, graph, node)</h3>
<p><b>Value:</b></p>
<pre>    for (count = 0, off = graph-&gt;nodes_start,                              \
         node = RTE_PTR_ADD(graph, off);                                   \
         count &lt; graph-&gt;nb_nodes;                                          \
         off = node-&gt;next, node = RTE_PTR_ADD(graph, off), count++)</pre>

<p>Macro to browse rte_node object after the graph creation</p>
<p>Definition at line <b>408</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_NODE_SOURCE_F (1ULL &lt;&lt; 0)</h3>
<p>Node type is source.</p>
<p>Definition at line <b>498</b> of file <b>rte_graph.h</b>.</p> <h3>#define RTE_NODE_REGISTER( node)</h3>
<p><b>Value:</b></p>
<pre>    RTE_INIT(rte_node_register_##node)                                     \
    {                                                                      \
        node.parent_id = RTE_NODE_ID_INVALID;                          \
        node.id = __rte_node_register(&amp;node);                          \
    }</pre>

<p>Register a static node.</p>

<p>The static node is registered through the constructor scheme, thereby, it can be used in a multi-process scenario.</p>

<p><b>Parameters</b></p>
<p><i>node</i> Valid node pointer with name, process function, and next_nodes.</p>
<p>Definition at line <b>533</b> of file <b>rte_graph.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint32_t <b>rte_graph_off_t</b></h3>
<p>Graph offset type.</p>
<p>Definition at line <b>41</b> of file <b>rte_graph.h</b>.</p> <h3><b>typedef</b> uint32_t <b>rte_node_t</b></h3>
<p>Node id type.</p>
<p>Definition at line <b>42</b> of file <b>rte_graph.h</b>.</p> <h3><b>typedef</b> uint16_t <b>rte_edge_t</b></h3>
<p>Edge id type.</p>
<p>Definition at line <b>43</b> of file <b>rte_graph.h</b>.</p> <h3><b>typedef</b> uint16_t <b>rte_graph_t</b></h3>
<p>Graph id type.</p>
<p>Definition at line <b>44</b> of file <b>rte_graph.h</b>.</p> <h3><b>typedef</b> uint16_t(* rte_node_process_t) (struct rte_graph *graph, struct rte_node *node, void **objs, uint16_t nb_objs)</h3>
<p>Node stats within cluster of graphs Node process function.</p>

<p>The function invoked when the worker thread walks on nodes using rte_graph_walk().</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Pointer to the graph object.
<br/>
<i>node</i> Pointer to the node object.
<br/>
<i>objs</i> Pointer to an array of objects to be processed.
<br/>
<i>nb_objs</i> Number of objects in the array.</p>
<p><b>Returns</b></p>
<p>Number of objects processed.</p>
<p><b>See also</b></p>
<p>rte_graph_walk()</p>
<p>Definition at line <b>95</b> of file <b>rte_graph.h</b>.</p> <h3><b>typedef</b> int(* rte_node_init_t) (const struct rte_graph *graph, struct rte_node *node)</h3>
<p>Node initialization function.</p>

<p>The function invoked when the user creates the graph using <b>rte_graph_create()</b></p>

<p><b>Parameters</b></p>
<p><i>graph</i> Pointer to the graph object.
<br/>
<i>node</i> Pointer to the node object.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0: Success. -&lt;0: Failure.</dd>
</dl> <p><b>See also</b></p>
<p><b>rte_graph_create()</b></p>
<p>Definition at line <b>115</b> of file <b>rte_graph.h</b>.</p> <h3><b>typedef</b> void(* rte_node_fini_t) (const struct rte_graph *graph, struct rte_node *node)</h3>
<p>Node finalization function.</p>

<p>The function invoked when the user destroys the graph using <b>rte_graph_destroy()</b>.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Pointer to the graph object.
<br/>
<i>node</i> Pointer to the node object.</p>
<p><b>See also</b></p>
<p><b>rte_graph_destroy()</b></p>
<p>Definition at line <b>131</b> of file <b>rte_graph.h</b>.</p> <h3><b>typedef</b> int(* rte_graph_cluster_stats_cb_t) (bool is_first, bool is_last, void *cookie, const struct <b>rte_graph_cluster_node_stats</b> *stats)</h3>
<p>Graph cluster stats callback.</p>

<p><b>Parameters</b></p>
<p><i>is_first</i> Flag to denote that stats are of the first node.
<br/>
<i>is_last</i> Flag to denote that stats are of the last node.
<br/>
<i>cookie</i> Cookie supplied during stats creation.
<br/>
<i>stats</i> Node cluster stats data.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0: Success. -&lt;0: Failure.</dd>
</dl> <p>Definition at line <b>150</b> of file <b>rte_graph.h</b>.</p> <h3><b>typedef</b> void(* packets_enqueued_cb) (struct rte_graph *graph, uint64_t cb_priv)</h3>
<p>Graph dispatch enqueue notification callback.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Current graph.
<br/>
<i>cb_priv</i> Opaque argument given to the callback.</p>
<p>Definition at line <b>161</b> of file <b>rte_graph.h</b>.</p> <h2>Function Documentation</h2> <h3><b>rte_graph_t</b> rte_graph_create (const char * name, struct <b>rte_graph_param</b> * prm)</h3>
<p>Create Graph.</p>

<p>Create memory reel, detect loops and find isolated nodes.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Unique name for this graph.
<br/>
<i>prm</i> Graph parameter, includes node names and count to be included in this graph.</p>
<p><b>Returns</b></p>
<p>Unique graph id on success, RTE_GRAPH_ID_INVALID otherwise.</p> <h3>int rte_graph_destroy (<b>rte_graph_t</b> id)</h3>
<p>Destroy Graph.</p>

<p>Free Graph memory reel.</p>

<p><b>Parameters</b></p>
<p><i>id</i> id of the graph to destroy.</p>
<p><b>Returns</b></p>
<p>0 on success, error otherwise.</p> <h3><b>rte_graph_t</b> rte_graph_clone (<b>rte_graph_t</b> id, const char * name, struct <b>rte_graph_param</b> * prm)</h3>
<p>Clone Graph.</p>

<p>Clone a graph from static graph (graph created from <b>rte_graph_create()</b>). And all cloned graphs attached to the parent graph MUST be destroyed together for fast schedule design limitation (stop ALL graph walk firstly).</p>

<p><b>Parameters</b></p>
<p><i>id</i> Static graph id to clone from.
<br/>
<i>name</i> Name of the new graph. The library prepends the parent graph name to the user-specified name. The final graph name will be, &quot;parent graph name&quot; + &quot;-&quot; + name.
<br/>
<i>prm</i> Graph parameter, includes model-specific parameters in this graph.</p>
<p><b>Returns</b></p>
<p>Valid graph id on success, RTE_GRAPH_ID_INVALID otherwise.</p> <h3><b>rte_graph_t</b> rte_graph_from_name (const char * name)</h3>
<p>Get graph id from graph name.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the graph to get id.</p>
<p><b>Returns</b></p>
<p>Graph id on success, RTE_GRAPH_ID_INVALID otherwise.</p> <h3>char * rte_graph_id_to_name (<b>rte_graph_t</b> id)</h3>
<p>Get graph name from graph id.</p>

<p><b>Parameters</b></p>
<p><i>id</i> id of the graph to get name.</p>
<p><b>Returns</b></p>
<p>Graph name on success, NULL otherwise.</p> <h3>int rte_graph_export (const char * name, FILE * f)</h3>
<p>Export the graph as graph viz dot file</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the graph to export.
<br/>
<i>f</i> File pointer to export the graph.</p>
<p><b>Returns</b></p>
<p>0 on success, error otherwise.</p> <h3>int rte_graph_model_mcore_dispatch_core_bind (<b>rte_graph_t</b> id, int lcore)</h3>
<p>Bind graph with specific lcore for mcore dispatch model.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Graph id to get the pointer of graph object
<br/>
<i>lcore</i> The lcore where the graph will run on</p>
<p><b>Returns</b></p>
<p>0 on success, error otherwise.</p> <h3>void rte_graph_model_mcore_dispatch_core_unbind (<b>rte_graph_t</b> id)</h3>
<p>Unbind graph with lcore for mcore dispatch model</p>

<p><b>Parameters</b></p>
<p><i>id</i> Graph id to get the pointer of graph object</p> <h3>struct rte_graph * rte_graph_lookup (const char * name)</h3>
<p>Get graph object from its name.</p>

<p>Typical usage of this API to get graph objects in the worker thread and followed calling rte_graph_walk() in a loop.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the graph.</p>
<p><b>Returns</b></p>
<p>Graph pointer on success, NULL otherwise.</p>
<p><b>See also</b></p>
<p>rte_graph_walk()</p> <h3><b>rte_graph_t</b> rte_graph_max_count (void )</h3>
<p>Get maximum number of graph available.</p>

<p><b>Returns</b></p>
<p>Maximum graph count.</p> <h3>void rte_graph_dump (FILE * f, <b>rte_graph_t</b> id)</h3>
<p>Dump the graph information to file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> File pointer to dump graph info.
<br/>
<i>id</i> Graph id to get graph info.</p> <h3>void rte_graph_list_dump (FILE * f)</h3>
<p>Dump all graphs information to file</p>

<p><b>Parameters</b></p>
<p><i>f</i> File pointer to dump graph info.</p> <h3>void rte_graph_obj_dump (FILE * f, struct rte_graph * graph, bool all)</h3>
<p>Dump graph information along with node info to file</p>

<p><b>Parameters</b></p>
<p><i>f</i> File pointer to dump graph info.
<br/>
<i>graph</i> Graph pointer to get graph info.
<br/>
<i>all</i> true to dump nodes in the graph.</p> <h3>struct rte_node * rte_graph_node_get (<b>rte_graph_t</b> graph_id, <b>rte_node_t</b> node_id)</h3>
<p>Get node object with in graph from id.</p>

<p><b>Parameters</b></p>
<p><i>graph_id</i> Graph id to get node pointer from.
<br/>
<i>node_id</i> Node id to get node pointer.</p>
<p><b>Returns</b></p>
<p>Node pointer on success, NULL otherwise.</p> <h3>struct rte_node * rte_graph_node_get_by_name (const char * graph, const char * name)</h3>
<p>Get node pointer with in graph from name.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph name to get node pointer from.
<br/>
<i>name</i> Node name to get the node pointer.</p>
<p><b>Returns</b></p>
<p>Node pointer on success, NULL otherwise.</p> <h3>struct rte_graph_cluster_stats * rte_graph_cluster_stats_create (const struct <b>rte_graph_cluster_stats_param</b> * prm)</h3>
<p>Create graph stats cluster to aggregate runtime node stats.</p>

<p><b>Parameters</b></p>
<p><i>prm</i> Parameters including file pointer to dump stats, Graph pattern to create cluster and callback function.</p>
<p><b>Returns</b></p>
<p>Valid pointer on success, NULL otherwise.</p> <h3>void rte_graph_cluster_stats_destroy (struct rte_graph_cluster_stats * stat)</h3>
<p>Destroy cluster stats.</p>

<p><b>Parameters</b></p>
<p><i>stat</i> Valid cluster pointer to destroy.</p> <h3>void rte_graph_cluster_stats_get (struct rte_graph_cluster_stats * stat, bool skip_cb)</h3>
<p>Get stats to application.</p>

<p><b>Parameters</b></p>
<p><i>stat</i> Cluster status.
<br/>
<i>skip_cb</i> true to skip callback function invocation.</p> <h3>void rte_graph_cluster_stats_reset (struct rte_graph_cluster_stats * stat)</h3>
<p>Reset cluster stats to zero.</p>

<p><b>Parameters</b></p>
<p><i>stat</i> Valid cluster stats pointer.</p> <h3><b>rte_node_t</b> __rte_node_register (const struct <b>rte_node_register</b> * node)</h3>
<p>Register new packet processing node. Nodes can be registered dynamically via this call or statically via the RTE_NODE_REGISTER macro.</p>

<p><b>Parameters</b></p>
<p><i>node</i> Valid node pointer with name, process function and next_nodes.</p>
<p><b>Returns</b></p>
<p>Valid node id on success, RTE_NODE_ID_INVALID otherwise.</p>
<p><b>See also</b></p>
<p><b>RTE_NODE_REGISTER()</b></p> <h3><b>rte_node_t</b> rte_node_clone (<b>rte_node_t</b> id, const char * name)</h3>
<p>Clone a node from static node(node created from RTE_NODE_REGISTER).</p>

<p><b>Parameters</b></p>
<p><i>id</i> Static node id to clone from.
<br/>
<i>name</i> Name of the new node. The library prepends the parent node name to the user-specified name. The final node name will be, &quot;parent node name&quot; + &quot;-&quot; + name.</p>
<p><b>Returns</b></p>
<p>Valid node id on success, RTE_NODE_ID_INVALID otherwise.</p> <h3><b>rte_node_t</b> rte_node_from_name (const char * name)</h3>
<p>Get node id from node name.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Valid node name. In the case of the cloned node, the name will be &quot;parent node name&quot; + &quot;-&quot; + name.</p>
<p><b>Returns</b></p>
<p>Valid node id on success, RTE_NODE_ID_INVALID otherwise.</p> <h3>char * rte_node_id_to_name (<b>rte_node_t</b> id)</h3>
<p>Get node name from node id.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Valid node id.</p>
<p><b>Returns</b></p>
<p>Valid node name on success, NULL otherwise.</p> <h3><b>rte_edge_t</b> rte_node_edge_count (<b>rte_node_t</b> id)</h3>
<p>Get the number of edges(next-nodes) for a node from node id.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Valid node id.</p>
<p><b>Returns</b></p>
<p>Valid edge count on success, RTE_EDGE_ID_INVALID otherwise.</p> <h3><b>rte_edge_t</b> rte_node_edge_update (<b>rte_node_t</b> id, <b>rte_edge_t</b> from, const char ** next_nodes, uint16_t nb_edges)</h3>
<p>Update the edges for a node from node id.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Valid node id.
<br/>
<i>from</i> Index to update the edges from. RTE_EDGE_ID_INVALID is valid, in that case, it will be added to the end of the list.
<br/>
<i>next_nodes</i> Name of the edges to update.
<br/>
<i>nb_edges</i> Number of edges to update.</p>
<p><b>Returns</b></p>
<p>Valid edge count on success, 0 otherwise.</p> <h3><b>rte_edge_t</b> rte_node_edge_shrink (<b>rte_node_t</b> id, <b>rte_edge_t</b> size)</h3>
<p>Shrink the edges to a given size.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Valid node id.
<br/>
<i>size</i> New size to shrink the edges.</p>
<p><b>Returns</b></p>
<p>New size on success, RTE_EDGE_ID_INVALID otherwise.</p> <h3><b>rte_node_t</b> rte_node_edge_get (<b>rte_node_t</b> id, char * next_nodes[])</h3>
<p>Get the edge names from a given node.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Valid node id.
<br/>
<i>next_nodes</i> Buffer to copy the edge names. The NULL value is allowed in that case, the function returns the size of the array that needs to be allocated.</p>
<p><b>Returns</b></p>
<p>When next_nodes == NULL, it returns the size of the array else number of item copied.</p> <h3><b>rte_node_t</b> rte_node_max_count (void )</h3>
<p>Get maximum nodes available.</p>

<p><b>Returns</b></p>
<p>Maximum nodes count.</p> <h3>void rte_node_dump (FILE * f, <b>rte_node_t</b> id)</h3>
<p>Dump node info to file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> File pointer to dump the node info.
<br/>
<i>id</i> Node id to get the info.</p> <h3>void rte_node_list_dump (FILE * f)</h3>
<p>Dump all node info to file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> File pointer to dump the node info.</p> <h3><b>__rte_always_inline</b> int rte_node_is_invalid (<b>rte_node_t</b> id) [static]</h3>
<p>Test the validity of node id.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Node id to check.</p>
<p><b>Returns</b></p>
<p>1 if valid id, 0 otherwise.</p>
<p>Definition at line <b>672</b> of file <b>rte_graph.h</b>.</p> <h3>__rte_experimental int rte_node_free (<b>rte_node_t</b> id)</h3>
<p>Release the memory allocated for a node created using RTE_NODE_REGISTER or rte_node_clone, if it is not linked to any graphs.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Node id to check.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0: Success. -&lt;0: Failure.</dd>
</dl> <h3><b>__rte_always_inline</b> int rte_edge_is_invalid (<b>rte_edge_t</b> id) [static]</h3>
<p>Test the validity of edge id.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Edge node id to check.</p>
<p><b>Returns</b></p>
<p>1 if valid id, 0 otherwise.</p>
<p>Definition at line <b>701</b> of file <b>rte_graph.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_graph_is_invalid (<b>rte_graph_t</b> id) [static]</h3>
<p>Test the validity of graph id.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Graph id to check.</p>
<p><b>Returns</b></p>
<p>1 if valid id, 0 otherwise.</p>
<p>Definition at line <b>716</b> of file <b>rte_graph.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_graph_has_stats_feature (void ) [static]</h3>
<p>Test stats feature support.</p>

<p><b>Returns</b></p>
<p>1 if stats enabled, 0 otherwise.</p>
<p>Definition at line <b>728</b> of file <b>rte_graph.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
