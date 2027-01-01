---
title: "rte_eth_dcb_tc_queue_mapping(3)"
name: "rte_eth_dcb_tc_queue_mapping"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_dcb_tc_queue_mapping/"
description: "rte_eth_dcb_tc_queue_mapping"
---

<p>rte_eth_dcb_tc_queue_mapping</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct { } tc_rxq [RTE_ETH_MAX_VMDQ_POOL][RTE_ETH_DCB_NUM_TCS] struct { } tc_txq [RTE_ETH_MAX_VMDQ_POOL][RTE_ETH_DCB_NUM_TCS]</p><h2>Detailed Description</h2>
<p>A structure used to get the information of queue and TC mapping on both Tx and Rx paths.</p>
<p>Definition at line <b>2006</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct { ... } tc_rxq[RTE_ETH_MAX_VMDQ_POOL][RTE_ETH_DCB_NUM_TCS]</h3>
<p>Rx queues assigned to tc per Pool</p> <h3>struct { ... } tc_txq[RTE_ETH_MAX_VMDQ_POOL][RTE_ETH_DCB_NUM_TCS]</h3>
<p>Rx queues assigned to tc per Pool</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
