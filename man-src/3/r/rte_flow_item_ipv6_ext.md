---
title: "rte_flow_item_ipv6_ext(3)"
name: "rte_flow_item_ipv6_ext"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_ipv6_ext/"
description: "rte_flow_item_ipv6_ext"
---

<p>rte_flow_item_ipv6_ext</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t next_hdr</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_IPV6_EXT</p>

<p>Matches the presence of any IPv6 extension header.</p>

<p>Normally preceded by any of:</p>

<ul> <li>RTE_FLOW_ITEM_TYPE_IPV6</li> <li>RTE_FLOW_ITEM_TYPE_IPV6_EXT</li>
</ul>
<p>Definition at line <b>1436</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t next_hdr</h3>
<p>Next header.</p>
<p>Definition at line <b>1437</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
