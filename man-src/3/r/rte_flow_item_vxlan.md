---
title: "rte_flow_item_vxlan(3)"
name: "rte_flow_item_vxlan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_vxlan/"
description: "rte_flow_item_vxlan"
---

<p>rte_flow_item_vxlan</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_VXLAN.</p>

<p>Matches a VXLAN header (RFC 7348), including GPE (draft-ietf-nvo3-vxlan-gpe-13.txt) and GBP (draft-smith-vxlan-group-policy-05.txt).</p>

<p>GPE is distinguished with its UDP port. UDP port may be specified with <b>rte_eth_dev_udp_tunnel_port_add()</b><b>.</b></p>
<p>Definition at line <b>1112</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t flags</h3>
<p>Normally 0x08 (I flag).</p>
<p>Definition at line <b>1119</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t rsvd0[3]</h3>
<p>Reserved, normally 0x000000.</p>
<p>Definition at line <b>1120</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t vni[3]</h3>
<p>VXLAN identifier.</p>
<p>Definition at line <b>1121</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t rsvd1</h3>
<p>Reserved, normally 0x00.</p>
<p>Definition at line <b>1122</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
