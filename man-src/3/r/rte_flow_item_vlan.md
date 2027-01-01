---
title: "rte_flow_item_vlan(3)"
name: "rte_flow_item_vlan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_vlan/"
description: "rte_flow_item_vlan"
---

<p>rte_flow_item_vlan</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t has_more_vlan:1 uint32_t reserved:31</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_VLAN</p>

<p>Matches an 802.1Q/ad VLAN tag.</p>

<p>The corresponding standard outer EtherType (TPID) values are RTE_ETHER_TYPE_VLAN or RTE_ETHER_TYPE_QINQ. It can be overridden by the preceding pattern item. If a VLAN item is present in the pattern, then only tagged packets will match the pattern. The field has_more_vlan can be used to match any type of tagged packets, instead of using the eth_proto field of hdr. If the eth_proto of hdr and has_more_vlan fields are not specified, then any tagged packets will match the pattern.</p>
<p>Definition at line <b>927</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> tci</h3>
<p>Tag control information.</p>
<p>Definition at line <b>934</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> inner_type</h3>
<p>Inner EtherType or TPID.</p>
<p>Definition at line <b>935</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_more_vlan</h3>
<p>Packet header contains at least one more VLAN, after this VLAN.</p>
<p>Definition at line <b>940</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero.</p>
<p>Definition at line <b>941</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
