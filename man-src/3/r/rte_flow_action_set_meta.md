---
title: "rte_flow_action_set_meta(3)"
name: "rte_flow_action_set_meta"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_set_meta/"
description: "rte_flow_action_set_meta"
---

<p>rte_flow_action_set_meta</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_SET_META</p>

<p>Set metadata. Metadata set by mbuf metadata dynamic field with RTE_MBUF_DYNFLAG_TX_METADATA flag on egress will be overridden by this action. On ingress, the metadata will be carried by mbuf metadata dynamic field with RTE_MBUF_DYNFLAG_RX_METADATA flag if set. The dynamic mbuf field must be registered in advance by <b>rte_flow_dynf_metadata_register()</b>.</p>

<p>Altering partial bits is supported with mask. For bits which have never been set, unpredictable value will be seen depending on driver implementation. For loopback/hairpin packet, metadata set on Rx/Tx may or may not be propagated to the other path depending on HW capability.</p>

<p>RTE_FLOW_ITEM_TYPE_META matches metadata.</p>
<p>Definition at line <b>3915</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
