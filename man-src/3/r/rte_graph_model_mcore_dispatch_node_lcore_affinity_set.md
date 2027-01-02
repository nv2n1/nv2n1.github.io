---
title: "rte_graph_model_mcore_dispatch_node_lcore_affinity_set(3)"
name: "rte_graph_model_mcore_dispatch_node_lcore_affinity_set"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_model_mcore_dispatch_node_lcore_affinity_set/"
description: "rte_graph_model_mcore_dispatch.h"
---

<p>rte_graph_model_mcore_dispatch.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_errno.h&gt;
#include &lt;rte_mempool.h&gt;
#include &lt;rte_memzone.h&gt;
#include &lt;rte_ring.h&gt;
#include 'rte_graph_worker_common.h'</code></pre><h3>Functions</h3><pre><code>int rte_graph_model_mcore_dispatch_node_lcore_affinity_set (const char *name, unsigned int lcore_id)
static void rte_graph_walk_mcore_dispatch (struct rte_graph *graph)</code></pre><h2>Detailed Description</h2>
<p>These APIs allow to set core affinity with the node and only used for mcore dispatch model.</p>
<p>Definition in file <b>rte_graph_model_mcore_dispatch.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_graph_model_mcore_dispatch_node_lcore_affinity_set (const char * name, unsigned int lcore_id)</h3>
<p>Set lcore affinity with the node used for mcore dispatch model.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Valid node name. In the case of the cloned node, the name will be &quot;parent node name&quot; + &quot;-&quot; + name.
<br/>
<i>lcore_id</i> The lcore ID value.</p>
<p><b>Returns</b></p>
<p>0 on success, error otherwise.</p> <h3>void rte_graph_walk_mcore_dispatch (struct rte_graph * graph) [inline], [static]</h3>
<p>Perform graph walk on the circular buffer and invoke the process function of the nodes and collect the stats.</p>

<p><b>Parameters</b></p>
<p><i>graph</i> Graph pointer returned from rte_graph_lookup function.</p>
<p><b>See also</b></p>
<p><b>rte_graph_lookup()</b></p>
<p>Definition at line <b>89</b> of file <b>rte_graph_model_mcore_dispatch.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
