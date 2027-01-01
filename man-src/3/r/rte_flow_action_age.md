---
title: "rte_flow_action_age(3)"
name: "rte_flow_action_age"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_age/"
description: "rte_flow_action_age"
---

<p>rte_flow_action_age</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t timeout:24 uint32_t reserved:8 void * context</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_AGE</p>

<p>Report flow as aged-out if timeout passed without any matching on the flow. RTE_ETH_EVENT_FLOW_AGED event is triggered when a port detects new aged-out flows.</p>

<p>The flow context and the flow handle will be reported by the either rte_flow_get_aged_flows or rte_flow_get_q_aged_flows APIs.</p>
<p>Definition at line <b>3385</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t timeout</h3>
<p>Time in seconds.</p>
<p>Definition at line <b>3386</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero.</p>
<p>Definition at line <b>3387</b> of file <b>rte_flow.h</b>.</p> <h3>void* context</h3>
<p>The user flow context, NULL means the rte_flow pointer.</p>
<p>Definition at line <b>3389</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
