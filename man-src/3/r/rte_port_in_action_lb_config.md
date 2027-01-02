---
title: "rte_port_in_action_lb_config(3)"
name: "rte_port_in_action_lb_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_in_action_lb_config/"
description: "rte_port_in_action_lb_config"
---

<p>rte_port_in_action_lb_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_in_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t key_size uint32_t key_offset uint8_t key_mask [RTE_PORT_IN_ACTION_LB_KEY_SIZE_MAX] rte_table_hash_op_hash f_hash uint64_t seed uint32_t port_id [RTE_PORT_IN_ACTION_LB_TABLE_SIZE]</p><h2>Detailed Description</h2>
<p>Load balance action configuration (per action profile).</p>
<p>Definition at line <b>122</b> of file <b>rte_port_in_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t key_size</h3>
<p>Key size (number of bytes).</p>
<p>Definition at line <b>124</b> of file <b>rte_port_in_action.h</b>.</p> <h3>uint32_t key_offset</h3>
<p>Key offset within the input packet buffer. Offset 0 points to the first byte of the MBUF structure.</p>
<p>Definition at line <b>129</b> of file <b>rte_port_in_action.h</b>.</p> <h3>uint8_t key_mask[<b>RTE_PORT_IN_ACTION_LB_KEY_SIZE_MAX</b>]</h3>
<p>Key mask(<i>key_size</i> bytes are valid).</p>
<p>Definition at line <b>132</b> of file <b>rte_port_in_action.h</b>.</p> <h3><b>rte_table_hash_op_hash</b> f_hash</h3>
<p>Hash function.</p>
<p>Definition at line <b>135</b> of file <b>rte_port_in_action.h</b>.</p> <h3>uint64_t seed</h3>
<p>Seed value for <i>f_hash</i>.</p>
<p>Definition at line <b>138</b> of file <b>rte_port_in_action.h</b>.</p> <h3>uint32_t port_id[<b>RTE_PORT_IN_ACTION_LB_TABLE_SIZE</b>]</h3>
<p>Table defining the weight of each pipeline output port. The weights are set in 1/RTE_PORT_IN_ACTION_LB_TABLE_SIZE increments. To assign a weight of N/RTE_PORT_IN_ACTION_LB_TABLE_SIZE to a given output port (0 &lt;= N &lt;= RTE_PORT_IN_ACTION_LB_TABLE_SIZE), the output port needs to show up exactly N times in this table. Can be updated later.</p>

<p><b>See also</b></p>
<p>struct <b>rte_port_in_action_lb_params</b></p>
<p>Definition at line <b>148</b> of file <b>rte_port_in_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
