---
title: "rte_graph_worker_model_no_check_get(3)"
name: "rte_graph_worker_model_no_check_get"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_worker_model_no_check_get/"
description: "rte_graph_worker_common.h"
---

<p>rte_graph_worker_common.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;
#include &lt;stdalign.h&gt;
#include &lt;stddef.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_cycles.h&gt;
#include &lt;rte_prefetch.h&gt;
#include &lt;rte_memcpy.h&gt;
#include &lt;rte_memory.h&gt;
#include 'rte_graph.h'</code></pre><h3>Data Structures</h3><p>struct rte_node::__rte_cache_aligned</p><h3>Macros</h3><pre><code>#define RTE_GRAPH_MODEL_RTC 0
#define RTE_GRAPH_MODEL_MCORE_DISPATCH 1
#define RTE_GRAPH_MODEL_DEFAULT RTE_GRAPH_MODEL_RTC</code></pre><h3>Functions</h3><pre><code>static void rte_node_enqueue (struct rte_graph *graph, struct rte_node *node, rte_edge_t next, void **objs, uint16_t nb_objs)
static void rte_node_enqueue_x1 (struct rte_graph *graph, struct rte_node *node, rte_edge_t next, void *obj)
static void rte_node_enqueue_x2 (struct rte_graph *graph, struct rte_node *node, rte_edge_t next, void *obj0, void *obj1)
static void rte_node_enqueue_x4 (struct rte_graph *graph, struct rte_node *node, rte_edge_t next, void *obj0, void *obj1, void *obj2, void *obj3)
static void rte_node_enqueue_next (struct rte_graph *graph, struct rte_node *node, rte_edge_t *nexts, void **objs, uint16_t nb_objs)
static void ** rte_node_next_stream_get (struct rte_graph *graph, struct rte_node *node, rte_edge_t next, uint16_t nb_objs)
static void rte_node_next_stream_put (struct rte_graph *graph, struct rte_node *node, rte_edge_t next, uint16_t idx)
static void rte_node_next_stream_move (struct rte_graph *graph, struct rte_node *src, rte_edge_t next)
bool rte_graph_model_is_valid (uint8_t model)
int rte_graph_worker_model_set (uint8_t model)
uint8_t rte_graph_worker_model_get (struct rte_graph *graph)
static __rte_always_inline uint8_t rte_graph_worker_model_no_check_get (struct rte_graph *graph)
static __rte_experimental void rte_node_xstat_increment (struct rte_node *node, uint16_t xstat_id, uint64_t value)</code></pre><h2>Detailed Description</h2>
<p>This API allows a worker thread to walk over a graph and nodes to create, process, enqueue and move streams of objects to the next nodes.</p>
<p>Definition in file <b>rte_graph_worker_common.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_GRAPH_MODEL_RTC 0</h3>
<p>Graph worker models Run-To-Completion model. It is the default model.</p>
<p>Definition at line <b>33</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>#define RTE_GRAPH_MODEL_MCORE_DISPATCH 1</h3>
<p>Dispatch model to support cross-core dispatching within core affinity.</p>
<p>Definition at line <b>34</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>#define RTE_GRAPH_MODEL_DEFAULT <b>RTE_GRAPH_MODEL_RTC</b></h3>
<p>Default graph model.</p>
<p>Definition at line <b>36</b> of file <b>rte_graph_worker_common.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_node_enqueue (struct rte_graph * graph, struct rte_node * node, <b>rte_edge_t</b> next, void ** objs, uint16_t nb_objs) [inline], [static]</h3>
<p>Enqueue the objs to next node for further processing and set the next node to pending state in the circular buffer.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from <b>rte_graph_lookup()</b>.
<br/>
<i>node</i> Current node pointer.
<br/>
<i>next</i> Relative next node index to enqueue objs.
<br/>
<i>objs</i> Objs to enqueue.
<br/>
<i>nb_objs</i> Number of objs to enqueue.</p>
<p>Definition at line <b>310</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>void rte_node_enqueue_x1 (struct rte_graph * graph, struct rte_node * node, <b>rte_edge_t</b> next, void * obj) [inline], [static]</h3>
<p>Enqueue only one obj to next node for further processing and set the next node to pending state in the circular buffer.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from <b>rte_graph_lookup()</b>.
<br/>
<i>node</i> Current node pointer.
<br/>
<i>next</i> Relative next node index to enqueue objs.
<br/>
<i>obj</i> Obj to enqueue.</p>
<p>Definition at line <b>336</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>void rte_node_enqueue_x2 (struct rte_graph * graph, struct rte_node * node, <b>rte_edge_t</b> next, void * obj0, void * obj1) [inline], [static]</h3>
<p>Enqueue only two objs to next node for further processing and set the next node to pending state in the circular buffer. Same as rte_node_enqueue_x1 but enqueue two objs.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from <b>rte_graph_lookup()</b>.
<br/>
<i>node</i> Current node pointer.
<br/>
<i>next</i> Relative next node index to enqueue objs.
<br/>
<i>obj0</i> Obj to enqueue.
<br/>
<i>obj1</i> Obj to enqueue.</p>
<p>Definition at line <b>365</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>void rte_node_enqueue_x4 (struct rte_graph * graph, struct rte_node * node, <b>rte_edge_t</b> next, void * obj0, void * obj1, void * obj2, void * obj3) [inline], [static]</h3>
<p>Enqueue only four objs to next node for further processing and set the next node to pending state in the circular buffer. Same as rte_node_enqueue_x1 but enqueue four objs.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from <b>rte_graph_lookup()</b>.
<br/>
<i>node</i> Current node pointer.
<br/>
<i>next</i> Relative next node index to enqueue objs.
<br/>
<i>obj0</i> 1st obj to enqueue.
<br/>
<i>obj1</i> 2nd obj to enqueue.
<br/>
<i>obj2</i> 3rd obj to enqueue.
<br/>
<i>obj3</i> 4th obj to enqueue.</p>
<p>Definition at line <b>399</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>void rte_node_enqueue_next (struct rte_graph * graph, struct rte_node * node, <b>rte_edge_t</b> * nexts, void ** objs, uint16_t nb_objs) [inline], [static]</h3>
<p>Enqueue objs to multiple next nodes for further processing and set the next nodes to pending state in the circular buffer. objs[i] will be enqueued to nexts[i].</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from <b>rte_graph_lookup()</b>.
<br/>
<i>node</i> Current node pointer.
<br/>
<i>nexts</i> List of relative next node indices to enqueue objs.
<br/>
<i>objs</i> List of objs to enqueue.
<br/>
<i>nb_objs</i> Number of objs to enqueue.</p>
<p>Definition at line <b>432</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>void ** rte_node_next_stream_get (struct rte_graph * graph, struct rte_node * node, <b>rte_edge_t</b> next, uint16_t nb_objs) [inline], [static]</h3>
<p>Get the stream of next node to enqueue the objs. Once done with the updating the objs, needs to call rte_node_next_stream_put to put the next node to pending state.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from <b>rte_graph_lookup()</b>.
<br/>
<i>node</i> Current node pointer.
<br/>
<i>next</i> Relative next node index to get stream.
<br/>
<i>nb_objs</i> Requested free size of the next stream.</p>
<p><b>Returns</b></p>
<p>Valid next stream on success.</p>
<p><b>See also</b></p>
<p><b>rte_node_next_stream_put()</b>.</p>
<p>Definition at line <b>461</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>void rte_node_next_stream_put (struct rte_graph * graph, struct rte_node * node, <b>rte_edge_t</b> next, uint16_t idx) [inline], [static]</h3>
<p>Put the next stream to pending state in the circular buffer for further processing. Should be invoked after <b>rte_node_next_stream_get()</b>.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from <b>rte_graph_lookup()</b>.
<br/>
<i>node</i> Current node pointer.
<br/>
<i>next</i> Relative next node index..
<br/>
<i>idx</i> Number of objs updated in the stream after getting the stream using rte_node_next_stream_get.</p>
<p><b>See also</b></p>
<p><b>rte_node_next_stream_get()</b>.</p>
<p>Definition at line <b>491</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>void rte_node_next_stream_move (struct rte_graph * graph, struct rte_node * src, <b>rte_edge_t</b> next) [inline], [static]</h3>
<p>Home run scenario, Enqueue all the objs of current node to next node in optimized way by swapping the streams of both nodes. Performs good when next node is already not in pending state. If next node is already in pending state then normal enqueue will be used.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from <b>rte_graph_lookup()</b>.
<br/>
<i>src</i> Current node pointer.
<br/>
<i>next</i> Relative next node index.</p>
<p>Definition at line <b>519</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>bool rte_graph_model_is_valid (uint8_t model)</h3>
<p>Test the validity of model.</p>

<p><b>Parameters</b></p>
<p><i>model</i> Model to check.</p>
<p><b>Returns</b></p>
<p>True if graph model is valid, false otherwise.</p> <h3>int rte_graph_worker_model_set (uint8_t model)</h3>
<p><b>Note</b></p>
<p>This function does not perform any locking, and is only safe to call before graph running. It will set all graphs the same model.</p>
<p><b>Parameters</b></p>
<p><i>model</i> Name of the graph worker model.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 otherwise.</p> <h3>uint8_t rte_graph_worker_model_get (struct rte_graph * graph)</h3>
<p>Get the graph worker model</p>

<p><b>Note</b></p>
<p>All graph will use the same model and this function will get model from the first one. Used for slow path.</p>
<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer.</p>
<p><b>Returns</b></p>
<p>Graph worker model on success.</p> <h3><b>__rte_always_inline</b> uint8_t rte_graph_worker_model_no_check_get (struct rte_graph * graph) [static]</h3>
<p>Get the graph worker model without check</p>

<p><b>Note</b></p>
<p>All graph will use the same model and this function will get model from the first one. Used for fast path.</p>
<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer.</p>
<p><b>Returns</b></p>
<p>Graph worker model on success.</p>
<p>Definition at line <b>590</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>__rte_experimental void rte_node_xstat_increment (struct rte_node * node, uint16_t xstat_id, uint64_t value) [inline], [static]</h3>
<p>Increment Node xstat count.</p>

<p>Increment the count of an xstat for a given node.</p>

<p><b>Parameters</b></p>
<p><i>node</i> Pointer to the node.
<br/>
<i>xstat_id</i> xstat ID.
<br/>
<i>value</i> Value to increment.</p>
<p>Definition at line <b>609</b> of file <b>rte_graph_worker_common.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
