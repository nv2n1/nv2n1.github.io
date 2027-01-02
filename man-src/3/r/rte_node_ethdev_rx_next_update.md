---
title: "rte_node_ethdev_rx_next_update(3)"
name: "rte_node_ethdev_rx_next_update"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_ethdev_rx_next_update/"
description: "rte_node_eth_api.h"
---

<p>rte_node_eth_api.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_graph.h&gt;
#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_node_ethdev_config</p><h3>Functions</h3><pre><code>int rte_node_eth_config (struct rte_node_ethdev_config *cfg, uint16_t cnt, uint16_t nb_graphs)
__rte_experimental int rte_node_ethdev_rx_next_update (rte_node_t id, const char *edge_name)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>This API allows to setup ethdev_rx and ethdev_tx nodes and its queue associations.</p>
<p>Definition in file <b>rte_node_eth_api.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_node_eth_config (struct <b>rte_node_ethdev_config</b> * cfg, uint16_t cnt, uint16_t nb_graphs)</h3>
<p>Initializes ethdev nodes.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Array of ethdev config that identifies which port's ethdev_rx and ethdev_tx nodes need to be created and queue association.
<br/>
<i>cnt</i> Size of cfg array.
<br/>
<i>nb_graphs</i> Number of graphs that will be used.</p>
<p><b>Returns</b></p>
<p>0 on successful initialization, negative otherwise.</p> <h3>__rte_experimental int rte_node_ethdev_rx_next_update (<b>rte_node_t</b> id, const char * edge_name)</h3>
<p>Update ethdev rx next node.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Node id whose edge is to be updated.
<br/>
<i>edge_name</i> Name of the next node.</p>
<p><b>Returns</b></p> <ul> <li>EINVAL: Either of input parameters are invalid</li> <li>ENOMEM: If memory allocation failed</li> <li>0 on successful initialization.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
