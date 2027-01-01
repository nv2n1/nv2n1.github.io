---
title: "rte_eth_hairpin_cap(3)"
name: "rte_eth_hairpin_cap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_hairpin_cap/"
description: "rte_eth_hairpin_cap"
---

<p>rte_eth_hairpin_cap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t max_nb_queues uint16_t max_rx_2_tx uint16_t max_tx_2_rx uint16_t max_nb_desc struct rte_eth_hairpin_queue_cap rx_cap struct rte_eth_hairpin_queue_cap tx_cap</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>A structure used to return the hairpin capabilities that are supported.</p>
<p>Definition at line <b>1260</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t max_nb_queues</h3>
<p>The max number of hairpin queues (different bindings).</p>
<p>Definition at line <b>1262</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_rx_2_tx</h3>
<p>Max number of Rx queues to be connected to one Tx queue.</p>
<p>Definition at line <b>1264</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_tx_2_rx</h3>
<p>Max number of Tx queues to be connected to one Rx queue.</p>
<p>Definition at line <b>1266</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_nb_desc</h3>
<p>The max num of descriptors.</p>
<p>Definition at line <b>1267</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_hairpin_queue_cap</b> rx_cap</h3>
<p>Rx hairpin queue capabilities.</p>
<p>Definition at line <b>1268</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_hairpin_queue_cap</b> tx_cap</h3>
<p>Tx hairpin queue capabilities.</p>
<p>Definition at line <b>1269</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
