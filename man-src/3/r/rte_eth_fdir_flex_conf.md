---
title: "rte_eth_fdir_flex_conf(3)"
name: "rte_eth_fdir_flex_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fdir_flex_conf/"
description: "rte_eth_fdir_flex_conf"
---

<p>rte_eth_fdir_flex_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t nb_payloads uint16_t nb_flexmasks struct rte_eth_flex_payload_cfg flex_set [RTE_ETH_PAYLOAD_MAX] struct rte_eth_fdir_flex_mask flex_mask [RTE_ETH_FLOW_MAX]</p><h2>Detailed Description</h2>
<p>A structure used to define all flexible payload related setting include flex payload and flex mask</p>
<p>Definition at line <b>409</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t nb_payloads</h3>
<p>The number of following payload cfg</p>
<p>Definition at line <b>410</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t nb_flexmasks</h3>
<p>The number of following mask</p>
<p>Definition at line <b>411</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct <b>rte_eth_flex_payload_cfg</b> flex_set[RTE_ETH_PAYLOAD_MAX]</h3>
<p>Flex payload configuration for each payload type</p>
<p>Definition at line <b>412</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct <b>rte_eth_fdir_flex_mask</b> flex_mask[RTE_ETH_FLOW_MAX]</h3>
<p>Flex mask configuration for each flow type</p>
<p>Definition at line <b>414</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
