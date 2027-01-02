---
title: "rte_table_action_mtr_counters(3)"
name: "rte_table_action_mtr_counters"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_mtr_counters/"
description: "rte_table_action_mtr_counters"
---

<p>rte_table_action_mtr_counters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_table_action_mtr_counters_tc stats [RTE_TABLE_ACTION_TC_MAX] uint32_t tc_mask</p><h2>Detailed Description</h2>
<p>Meter action statistics counters (per table rule).</p>
<p>Definition at line <b>327</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_table_action_mtr_counters_tc</b> stats[<b>RTE_TABLE_ACTION_TC_MAX</b>]</h3>
<p>Stats counters for each of the <i>tc_mask</i> traffic classes.</p>
<p>Definition at line <b>329</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t tc_mask</h3>
<p>Bit mask defining which traffic class parameters are valid in <i>mtr</i>. If bit N is set in <i>tc_mask</i>, then parameters for traffic class N are valid in <i>mtr</i>.</p>
<p>Definition at line <b>335</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
