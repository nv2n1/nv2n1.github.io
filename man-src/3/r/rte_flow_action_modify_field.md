---
title: "rte_flow_action_modify_field(3)"
name: "rte_flow_action_modify_field"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_modify_field/"
description: "rte_flow_action_modify_field"
---

<p>rte_flow_action_modify_field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_flow_modify_op operation struct rte_flow_field_data dst struct rte_flow_field_data src uint32_t width</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</p>

<p>Modify a destination header field according to the specified operation. Another field of the packet can be used as a source as well as tag, mark, metadata, immediate value or a pointer to it.</p>
<p>Definition at line <b>4139</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_flow_modify_op</b> operation</h3>
<p>Operation to perform.</p>
<p>Definition at line <b>4140</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_field_data</b> dst</h3>
<p>Destination field.</p>
<p>Definition at line <b>4141</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_field_data</b> src</h3>
<p>Source field.</p>
<p>Definition at line <b>4142</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t width</h3>
<p>Number of bits to use from a source field.</p>
<p>Definition at line <b>4143</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
