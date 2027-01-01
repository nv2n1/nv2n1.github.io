---
title: "rte_flow_modify_conntrack(3)"
name: "rte_flow_modify_conntrack"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_modify_conntrack/"
description: "rte_flow_modify_conntrack"
---

<p>rte_flow_modify_conntrack</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_flow_action_conntrack new_ct uint32_t direction:1 uint32_t state:1 uint32_t reserved:30</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_CONNTRACK</p>

<p>Wrapper structure for the context update interface. Ports cannot support updating, and the only valid solution is to destroy the old context and create a new one instead.</p>
<p>Definition at line <b>4087</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_flow_action_conntrack</b> new_ct</h3>
<p>New connection tracking parameters to be updated.</p>
<p>Definition at line <b>4089</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t direction</h3>
<p>The direction field will be updated.</p>
<p>Definition at line <b>4091</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t state</h3>
<p>All the other fields except direction will be updated.</p>
<p>Definition at line <b>4093</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved bits for the future usage.</p>
<p>Definition at line <b>4095</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
