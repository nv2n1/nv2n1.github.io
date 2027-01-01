---
title: "rte_flow_item_port_id(3)"
name: "rte_flow_item_port_id"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_port_id/"
description: "rte_flow_item_port_id"
---

<p>rte_flow_item_port_id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t id</p><h2>Detailed Description</h2>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ITEM_TYPE_PORT_REPRESENTOR</b></p>
<p><b>RTE_FLOW_ITEM_TYPE_REPRESENTED_PORT</b></p> <p>RTE_FLOW_ITEM_TYPE_PORT_ID</p>

<p>Matches traffic originating from (ingress) or going to (egress) a given DPDK port ID.</p>

<p>Normally only supported if the port ID in question is known by the underlying PMD and related to the device the flow rule is created against.</p>
<p>Definition at line <b>817</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t id</h3>
<p>DPDK port ID.</p>
<p>Definition at line <b>818</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
