---
title: "RTE_VXLAN_GPE_DEFAULT_PORT(3)"
name: "rte_vxlan_gpe_default_port"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vxlan_gpe_default_port/"
description: "rte_vxlan.h"
---

<p>rte_vxlan.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_byteorder.h&gt;
#include &lt;rte_udp.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_vxlan_hdr struct rte_vxlan_gpe_hdr</p><h3>Macros</h3><pre><code>#define RTE_VXLAN_DEFAULT_PORT 4789
#define RTE_VXLAN_GPE_DEFAULT_PORT 4790
#define RTE_ETHER_VXLAN_HLEN (sizeof(struct rte_udp_hdr) + sizeof(struct rte_vxlan_hdr))
#define RTE_ETHER_VXLAN_GPE_HLEN
#define RTE_VXLAN_GPE_TYPE_IPV4 1
#define RTE_VXLAN_GPE_TYPE_IPV6 2
#define RTE_VXLAN_GPE_TYPE_ETH 3
#define RTE_VXLAN_GPE_TYPE_NSH 4
#define RTE_VXLAN_GPE_TYPE_MPLS 5
#define RTE_VXLAN_GPE_TYPE_GBP 6
#define RTE_VXLAN_GPE_TYPE_VBNG 7</code></pre><h2>Detailed Description</h2>
<p>VXLAN-related definitions</p>
<p>Definition in file <b>rte_vxlan.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_VXLAN_DEFAULT_PORT 4789</h3>
<p>VXLAN default port.</p>
<p>Definition at line <b>20</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_VXLAN_GPE_DEFAULT_PORT 4790</h3>
<p>VXLAN GPE port.</p>
<p>Definition at line <b>22</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_ETHER_VXLAN_HLEN (sizeof(struct <b>rte_udp_hdr</b>) + sizeof(struct <b>rte_vxlan_hdr</b>))</h3>
<p>VXLAN tunnel header length.</p>
<p>Definition at line <b>101</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_ETHER_VXLAN_GPE_HLEN</h3>
<p><b>Value:</b></p>
<pre>        (sizeof(struct rte_udp_hdr) + \
        sizeof(struct rte_vxlan_gpe_hdr))</pre>

<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_ETHER_VXLAN_HLEN</b></p>
<p>VXLAN-GPE tunnel header length.</p>
<p>Definition at line <b>138</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_VXLAN_GPE_TYPE_IPV4 1</h3>
<p>IPv4 Protocol.</p>
<p>Definition at line <b>142</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_VXLAN_GPE_TYPE_IPV6 2</h3>
<p>IPv6 Protocol.</p>
<p>Definition at line <b>143</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_VXLAN_GPE_TYPE_ETH 3</h3>
<p>Ethernet Protocol.</p>
<p>Definition at line <b>144</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_VXLAN_GPE_TYPE_NSH 4</h3>
<p>NSH Protocol.</p>
<p>Definition at line <b>145</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_VXLAN_GPE_TYPE_MPLS 5</h3>
<p>MPLS Protocol.</p>
<p>Definition at line <b>146</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_VXLAN_GPE_TYPE_GBP 6</h3>
<p>GBP Protocol.</p>
<p>Definition at line <b>147</b> of file <b>rte_vxlan.h</b>.</p> <h3>#define RTE_VXLAN_GPE_TYPE_VBNG 7</h3>
<p>vBNG Protocol.</p>
<p>Definition at line <b>148</b> of file <b>rte_vxlan.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
