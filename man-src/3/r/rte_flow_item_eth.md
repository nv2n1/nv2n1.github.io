---
title: "rte_flow_item_eth(3)"
name: "rte_flow_item_eth"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_eth/"
description: "rte_flow_item_eth"
---

<p>rte_flow_item_eth</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t has_vlan:1 uint32_t reserved:31</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_ETH</p>

<p>Matches an Ethernet header.</p>

<p>Inside hdr field, the sub-field ether_type stands either for EtherType or TPID, depending on whether the item is followed by a VLAN item or not. If two VLAN items follow, the sub-field refers to the outer one, which, in turn, contains the inner TPID in the similar header field. The innermost VLAN item contains a layer-3 EtherType. All of that follows the order seen on the wire.</p>

<p>If the field in question contains a TPID value, only tagged packets with the specified TPID will match the pattern. Alternatively, it's possible to match any type of tagged packets by means of the field has_vlan rather than use the EtherType/TPID field. Also, it's possible to leave the two fields unused. If this is the case, both tagged and untagged packets will match the pattern.</p>
<p>Definition at line <b>886</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_ether_addr dst</h3>
<p>Destination MAC.</p>
<p>Definition at line <b>893</b> of file <b>rte_flow.h</b>.</p> <h3>struct rte_ether_addr src</h3>
<p>Source MAC.</p>
<p>Definition at line <b>894</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> type</h3>
<p>EtherType or TPID.</p>
<p>Definition at line <b>895</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_vlan</h3>
<p>Packet header contains at least one VLAN.</p>
<p>Definition at line <b>899</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero.</p>
<p>Definition at line <b>900</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
