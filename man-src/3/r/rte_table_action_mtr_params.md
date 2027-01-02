---
title: "rte_table_action_mtr_params(3)"
name: "rte_table_action_mtr_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_mtr_params/"
description: "rte_table_action_mtr_params"
---

<p>rte_table_action_mtr_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_table_action_mtr_tc_params mtr [RTE_TABLE_ACTION_TC_MAX] uint32_t tc_mask</p><h2>Detailed Description</h2>
<p>Meter action parameters (per table rule).</p>
<p>Definition at line <b>313</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_table_action_mtr_tc_params</b> mtr[<b>RTE_TABLE_ACTION_TC_MAX</b>]</h3>
<p>Traffic meter and policer parameters for each of the <i>tc_mask</i> traffic classes.</p>
<p>Definition at line <b>317</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t tc_mask</h3>
<p>Bit mask defining which traffic class parameters are valid in <i>mtr</i>. If bit N is set in <i>tc_mask</i>, then parameters for traffic class N are valid in <i>mtr</i>.</p>
<p>Definition at line <b>323</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
