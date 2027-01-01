---
title: "rte_flow_item_aggr_affinity(3)"
name: "rte_flow_item_aggr_affinity"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_aggr_affinity/"
description: "rte_flow_item_aggr_affinity"
---

<p>rte_flow_item_aggr_affinity</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t affinity</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ITEM_TYPE_AGGR_AFFINITY</p>

<p>For multiple ports aggregated to a single DPDK port, match the aggregated port receiving the packets.</p>
<p>Definition at line <b>2330</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t affinity</h3>
<p>An aggregated port receiving the packets. Numbering starts from 1. Number of aggregated ports is reported by <b>rte_eth_dev_count_aggr_ports()</b>.</p>
<p>Definition at line <b>2336</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
