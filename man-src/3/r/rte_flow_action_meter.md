---
title: "rte_flow_action_meter(3)"
name: "rte_flow_action_meter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_meter/"
description: "rte_flow_action_meter"
---

<p>rte_flow_action_meter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t mtr_id</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_METER</p>

<p>Traffic metering and policing (MTR).</p>

<p>Packets matched by items of this type can be either dropped or passed to the next item with their color set by the MTR object.</p>
<p>Definition at line <b>3566</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t mtr_id</h3>
<p>MTR object ID created with <b>rte_mtr_create()</b>.</p>
<p>Definition at line <b>3567</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
