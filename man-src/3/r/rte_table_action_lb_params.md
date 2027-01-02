---
title: "rte_table_action_lb_params(3)"
name: "rte_table_action_lb_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_lb_params/"
description: "rte_table_action_lb_params"
---

<p>rte_table_action_lb_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t out [RTE_TABLE_ACTION_LB_TABLE_SIZE]</p><h2>Detailed Description</h2>
<p>Load balance action parameters (per table rule).</p>
<p>Definition at line <b>171</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t out[<b>RTE_TABLE_ACTION_LB_TABLE_SIZE</b>]</h3>
<p>Table defining the output values and their weights. The weights are set in 1/RTE_TABLE_ACTION_LB_TABLE_SIZE increments. To assign a weight of N/RTE_TABLE_ACTION_LB_TABLE_SIZE to a given output value (0 &lt;= N &lt;= RTE_TABLE_ACTION_LB_TABLE_SIZE), the same output value needs to show up exactly N times in this table.</p>
<p>Definition at line <b>178</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
