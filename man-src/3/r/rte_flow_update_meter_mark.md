---
title: "rte_flow_update_meter_mark(3)"
name: "rte_flow_update_meter_mark"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_update_meter_mark/"
description: "rte_flow_update_meter_mark"
---

<p>rte_flow_update_meter_mark</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_flow_action_meter_mark meter_mark uint32_t profile_valid:1 uint32_t policy_valid:1 uint32_t color_mode_valid:1 uint32_t state_valid:1 uint32_t reserved:28</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_METER_MARK</p>

<p>Wrapper structure for the context update interface.</p>
<p>Definition at line <b>4174</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_flow_action_meter_mark</b> meter_mark</h3>
<p>New meter_mark parameters to be updated.</p>
<p>Definition at line <b>4176</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t profile_valid</h3>
<p>The profile will be updated.</p>
<p>Definition at line <b>4178</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t policy_valid</h3>
<p>The policy will be updated.</p>
<p>Definition at line <b>4180</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t color_mode_valid</h3>
<p>The color mode will be updated.</p>
<p>Definition at line <b>4182</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t state_valid</h3>
<p>The meter state will be updated.</p>
<p>Definition at line <b>4184</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved bits for the future usage.</p>
<p>Definition at line <b>4186</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
