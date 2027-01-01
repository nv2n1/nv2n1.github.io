---
title: "rte_flow_action_port_id(3)"
name: "rte_flow_action_port_id"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_port_id/"
description: "rte_flow_action_port_id"
---

<p>rte_flow_action_port_id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t original:1 uint32_t reserved:31 uint32_t id</p><h2>Detailed Description</h2>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_PORT_REPRESENTOR</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_REPRESENTED_PORT</b></p> <p>RTE_FLOW_ACTION_TYPE_PORT_ID</p>

<p>Directs matching traffic to a given DPDK port ID.</p>

<p><b>See also</b></p>
<p><b>RTE_FLOW_ITEM_TYPE_PORT_ID</b></p>
<p>Definition at line <b>3552</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t original</h3>
<p>Use original DPDK port ID if possible.</p>
<p>Definition at line <b>3553</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero.</p>
<p>Definition at line <b>3554</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t id</h3>
<p>DPDK port ID.</p>
<p>Definition at line <b>3555</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
