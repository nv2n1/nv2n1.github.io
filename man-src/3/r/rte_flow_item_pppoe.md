---
title: "rte_flow_item_pppoe(3)"
name: "rte_flow_item_pppoe"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_pppoe/"
description: "rte_flow_item_pppoe"
---

<p>rte_flow_item_pppoe</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t version_type uint8_t code rte_be16_t session_id rte_be16_t length</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_PPPOE.</p>

<p>Matches a PPPoE header.</p>
<p>Definition at line <b>1655</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t version_type</h3>
<p>Version (4b), type (4b).</p>
<p>Definition at line <b>1659</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t code</h3>
<p>Message type.</p>
<p>Definition at line <b>1660</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> session_id</h3>
<p>Session identifier.</p>
<p>Definition at line <b>1661</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> length</h3>
<p>Payload length.</p>
<p>Definition at line <b>1662</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
