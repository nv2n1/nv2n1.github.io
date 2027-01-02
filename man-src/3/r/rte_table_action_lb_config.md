---
title: "rte_table_action_lb_config(3)"
name: "rte_table_action_lb_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_lb_config/"
description: "rte_table_action_lb_config"
---

<p>rte_table_action_lb_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t key_size uint32_t key_offset uint8_t key_mask [RTE_TABLE_ACTION_LB_KEY_SIZE_MAX] rte_table_hash_op_hash f_hash uint64_t seed uint32_t out_offset</p><h2>Detailed Description</h2>
<p>Load balance action configuration (per table action profile).</p>
<p>Definition at line <b>146</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t key_size</h3>
<p>Key size (number of bytes).</p>
<p>Definition at line <b>148</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t key_offset</h3>
<p>Key offset within the input packet buffer. Offset 0 points to the first byte of the MBUF structure.</p>
<p>Definition at line <b>153</b> of file <b>rte_table_action.h</b>.</p> <h3>uint8_t key_mask[<b>RTE_TABLE_ACTION_LB_KEY_SIZE_MAX</b>]</h3>
<p>Key mask (<i>key_size</i> bytes are valid).</p>
<p>Definition at line <b>156</b> of file <b>rte_table_action.h</b>.</p> <h3><b>rte_table_hash_op_hash</b> f_hash</h3>
<p>Hash function.</p>
<p>Definition at line <b>159</b> of file <b>rte_table_action.h</b>.</p> <h3>uint64_t seed</h3>
<p>Seed value for <i>f_hash</i>.</p>
<p>Definition at line <b>162</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t out_offset</h3>
<p>Output value offset within the input packet buffer. Offset 0 points to the first byte of the MBUF structure.</p>
<p>Definition at line <b>167</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
