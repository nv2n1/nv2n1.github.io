---
title: "rte_eth_fdir_action(3)"
name: "rte_eth_fdir_action"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fdir_action/"
description: "rte_eth_fdir_action"
---

<p>rte_eth_fdir_action</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t rx_queue enum rte_eth_fdir_behavior behavior enum rte_eth_fdir_status report_status uint8_t flex_off</p><h2>Detailed Description</h2>
<p>A structure used to define an action when match FDIR packet filter.</p>
<p>Definition at line <b>327</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t rx_queue</h3>
<p>Queue assigned to if FDIR match.</p>
<p>Definition at line <b>328</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>enum <b>rte_eth_fdir_behavior</b> behavior</h3>
<p>Behavior will be taken</p>
<p>Definition at line <b>329</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>enum <b>rte_eth_fdir_status</b> report_status</h3>
<p>Status report option</p>
<p>Definition at line <b>330</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t flex_off</h3>
<p>If report_status is RTE_ETH_FDIR_REPORT_ID_FLEX_4 or RTE_ETH_FDIR_REPORT_FLEX_8, flex_off specifies where the reported flex bytes start from in flexible payload.</p>
<p>Definition at line <b>331</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
