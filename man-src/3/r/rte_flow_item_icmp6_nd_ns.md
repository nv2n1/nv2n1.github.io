---
title: "rte_flow_item_icmp6_nd_ns(3)"
name: "rte_flow_item_icmp6_nd_ns"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_icmp6_nd_ns/"
description: "rte_flow_item_icmp6_nd_ns"
---

<p>rte_flow_item_icmp6_nd_ns</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t type uint8_t code rte_be16_t checksum rte_be32_t reserved struct rte_ipv6_addr target_addr</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_ICMP6_ND_NS</p>

<p>Matches an ICMPv6 neighbor discovery solicitation.</p>
<p>Definition at line <b>1496</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>ICMPv6 type, normally 135.</p>
<p>Definition at line <b>1497</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t code</h3>
<p>ICMPv6 code, normally 0.</p>
<p>Definition at line <b>1498</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> checksum</h3>
<p>ICMPv6 checksum.</p>
<p>Definition at line <b>1499</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be32_t</b> reserved</h3>
<p>Reserved, normally 0.</p>
<p>Definition at line <b>1500</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_ipv6_addr</b> target_addr</h3>
<p>Target address.</p>
<p>Definition at line <b>1501</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
