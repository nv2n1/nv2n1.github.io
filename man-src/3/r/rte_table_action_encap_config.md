---
title: "rte_table_action_encap_config(3)"
name: "rte_table_action_encap_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_encap_config/"
description: "rte_table_action_encap_config"
---

<p>rte_table_action_encap_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><pre><code>uint64_t encap_mask
union {
struct {
uint32_t data_offset
int vlan
int ip_version
} vxlan
};</code></pre><h2>Detailed Description</h2>
<p>Encap action configuration (per table action profile).</p>
<p>Definition at line <b>500</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t encap_mask</h3>
<p>Bit mask defining the set of packet encapsulations enabled for the current table action profile. If bit (1 &lt;&lt; N) is set in <i>encap_mask</i>, then packet encapsulation N is enabled, otherwise it is disabled.</p>

<p><b>See also</b></p>
<p>enum <b>rte_table_action_encap_type</b></p>
<p>Definition at line <b>507</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t data_offset</h3>
<p>Input packet to be encapsulated: offset within the input packet buffer to the start of the Ethernet frame to be encapsulated. Offset 0 points to the first byte of the MBUF structure.</p>
<p>Definition at line <b>517</b> of file <b>rte_table_action.h</b>.</p> <h3>int vlan</h3>
<p>Encapsulation header: non-zero when encapsulation header includes a VLAN tag, zero otherwise.</p>
<p>Definition at line <b>522</b> of file <b>rte_table_action.h</b>.</p> <h3>int ip_version</h3>
<p>Encapsulation header: IP version of the IP header within the encapsulation header. Non-zero for IPv4, zero for IPv6.</p>
<p>Definition at line <b>528</b> of file <b>rte_table_action.h</b>.</p> <h3>struct { ... } vxlan</h3>
<p>VXLAN specific configuration.</p> <h3>union { ... }</h3>
<p>Encapsulation type specific configuration.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
