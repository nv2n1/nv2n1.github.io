---
title: "rte_port_in_action_fltr_config(3)"
name: "rte_port_in_action_fltr_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_in_action_fltr_config/"
description: "rte_port_in_action_fltr_config"
---

<p>rte_port_in_action_fltr_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_in_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t key_offset uint8_t key_mask [RTE_PORT_IN_ACTION_FLTR_KEY_SIZE] uint8_t key [RTE_PORT_IN_ACTION_FLTR_KEY_SIZE] int filter_on_match uint32_t port_id</p><h2>Detailed Description</h2>
<p>Filter action configuration (per action profile).</p>
<p>Definition at line <b>76</b> of file <b>rte_port_in_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t key_offset</h3>
<p>Key offset within the input packet buffer. Offset 0 points to the first byte of the MBUF structure.</p>
<p>Definition at line <b>80</b> of file <b>rte_port_in_action.h</b>.</p> <h3>uint8_t key_mask[<b>RTE_PORT_IN_ACTION_FLTR_KEY_SIZE</b>]</h3>
<p>Key mask.</p>
<p>Definition at line <b>83</b> of file <b>rte_port_in_action.h</b>.</p> <h3>uint8_t key[<b>RTE_PORT_IN_ACTION_FLTR_KEY_SIZE</b>]</h3>
<p>Key value.</p>
<p>Definition at line <b>86</b> of file <b>rte_port_in_action.h</b>.</p> <h3>int filter_on_match</h3>
<p>When non-zero, all the input packets that match the <i>key</i> (with the <i>key_mask</i> applied) are sent to the pipeline output port <i>port_id</i>. When zero, all the input packets that do NOT match the <i>key</i> (with <i>key_mask</i> applied) are sent to the pipeline output port <i>port_id</i>.</p>
<p>Definition at line <b>93</b> of file <b>rte_port_in_action.h</b>.</p> <h3>uint32_t port_id</h3>
<p>Pipeline output port ID to send the filtered input packets to. Can be updated later.</p>

<p><b>See also</b></p>
<p>struct <b>rte_port_in_action_fltr_params</b></p>
<p>Definition at line <b>100</b> of file <b>rte_port_in_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
