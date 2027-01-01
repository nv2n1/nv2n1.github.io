---
title: "rte_flow_item_gre(3)"
name: "rte_flow_item_gre"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_gre/"
description: "rte_flow_item_gre"
---

<p>rte_flow_item_gre</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t c_rsvd0_ver rte_be16_t protocol</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_GRE.</p>

<p>Matches a GRE header.</p>
<p>Definition at line <b>1213</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> c_rsvd0_ver</h3>
<p>Checksum (1b), reserved 0 (12b), version (3b). Refer to RFC 2784.</p>
<p>Definition at line <b>1218</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> protocol</h3>
<p>Protocol type.</p>
<p>Definition at line <b>1219</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
