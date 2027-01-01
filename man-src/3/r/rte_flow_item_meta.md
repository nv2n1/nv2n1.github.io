---
title: "rte_flow_item_meta(3)"
name: "rte_flow_item_meta"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_meta/"
description: "rte_flow_item_meta"
---

<p>rte_flow_item_meta</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_META</p>

<p>Matches a specified metadata value. On egress, metadata can be set either by mbuf dynamic metadata field with RTE_MBUF_DYNFLAG_TX_METADATA flag or RTE_FLOW_ACTION_TYPE_SET_META. On ingress, RTE_FLOW_ACTION_TYPE_SET_META sets metadata for a packet and the metadata will be reported via mbuf metadata dynamic field with RTE_MBUF_DYNFLAG_RX_METADATA flag. The dynamic mbuf field must be registered in advance by <b>rte_flow_dynf_metadata_register()</b>.</p>
<p>Definition at line <b>1622</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
