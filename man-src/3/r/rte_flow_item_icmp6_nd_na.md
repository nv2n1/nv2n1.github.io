---
title: "rte_flow_item_icmp6_nd_na(3)"
name: "rte_flow_item_icmp6_nd_na"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_icmp6_nd_na/"
description: "rte_flow_item_icmp6_nd_na"
---

<p>rte_flow_item_icmp6_nd_na</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t type uint8_t code rte_be16_t checksum rte_be32_t rso_reserved struct rte_ipv6_addr target_addr</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_ICMP6_ND_NA</p>

<p>Matches an ICMPv6 neighbor discovery advertisement.</p>
<p>Definition at line <b>1517</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>ICMPv6 type, normally 136.</p>
<p>Definition at line <b>1518</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t code</h3>
<p>ICMPv6 code, normally 0.</p>
<p>Definition at line <b>1519</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> checksum</h3>
<p>ICMPv6 checksum.</p>
<p>Definition at line <b>1520</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be32_t</b> rso_reserved</h3>
<p>Route flag (1b), solicited flag (1b), override flag (1b), reserved (29b).</p>
<p>Definition at line <b>1525</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_ipv6_addr</b> target_addr</h3>
<p>Target address.</p>
<p>Definition at line <b>1526</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
