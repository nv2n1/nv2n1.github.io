---
title: "rte_port_in_action_lb_params(3)"
name: "rte_port_in_action_lb_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_in_action_lb_params/"
description: "rte_port_in_action_lb_params"
---

<p>rte_port_in_action_lb_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_in_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t port_id [RTE_PORT_IN_ACTION_LB_TABLE_SIZE]</p><h2>Detailed Description</h2>
<p>Load balance action parameters (per action).</p>
<p>Definition at line <b>152</b> of file <b>rte_port_in_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t port_id[<b>RTE_PORT_IN_ACTION_LB_TABLE_SIZE</b>]</h3>
<p>Table defining the weight of each pipeline output port. The weights are set in 1/RTE_PORT_IN_ACTION_LB_TABLE_SIZE increments. To assign a weight of N/RTE_PORT_IN_ACTION_LB_TABLE_SIZE to a given output port (0 &lt;= N &lt;= RTE_PORT_IN_ACTION_LB_TABLE_SIZE), the output port needs to show up exactly N times in this table.</p>
<p>Definition at line <b>159</b> of file <b>rte_port_in_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
