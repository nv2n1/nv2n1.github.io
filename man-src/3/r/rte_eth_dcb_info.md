---
title: "rte_eth_dcb_info(3)"
name: "rte_eth_dcb_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_dcb_info/"
description: "rte_eth_dcb_info"
---

<p>rte_eth_dcb_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t nb_tcs uint8_t prio_tc [RTE_ETH_DCB_NUM_USER_PRIORITIES] uint8_t tc_bws [RTE_ETH_DCB_NUM_TCS] struct rte_eth_dcb_tc_queue_mapping tc_queue</p><h2>Detailed Description</h2>
<p>A structure used to get the information of DCB. It includes TC UP mapping and queue TC mapping.</p>
<p>Definition at line <b>2023</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t nb_tcs</h3>
<p>number of TCs</p>
<p>Definition at line <b>2024</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t prio_tc[<b>RTE_ETH_DCB_NUM_USER_PRIORITIES</b>]</h3>
<p>Priority to tc</p>
<p>Definition at line <b>2025</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t tc_bws[RTE_ETH_DCB_NUM_TCS]</h3>
<p>Tx BW percentage for each TC</p>
<p>Definition at line <b>2026</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_dcb_tc_queue_mapping</b> tc_queue</h3>
<p>Rx queues assigned to tc</p>
<p>Definition at line <b>2028</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
