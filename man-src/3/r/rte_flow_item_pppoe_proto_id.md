---
title: "rte_flow_item_pppoe_proto_id(3)"
name: "rte_flow_item_pppoe_proto_id"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_pppoe_proto_id/"
description: "rte_flow_item_pppoe_proto_id"
---

<p>rte_flow_item_pppoe_proto_id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t proto_id</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_PPPOE_PROTO_ID.</p>

<p>Matches a PPPoE optional proto_id field.</p>

<p>It only applies to PPPoE session packets.</p>

<p>Normally preceded by any of:</p>

<ul> <li>RTE_FLOW_ITEM_TYPE_PPPOE</li> <li>RTE_FLOW_ITEM_TYPE_PPPOE_PROTO_ID</li>
</ul>
<p>Definition at line <b>1677</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> proto_id</h3>
<p>PPP protocol identifier.</p>
<p>Definition at line <b>1678</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
