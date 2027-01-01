---
title: "RTE_ETHER_GTP_HLEN(3)"
name: "rte_ether_gtp_hlen"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ether_gtp_hlen/"
description: "rte_gtp.h"
---

<p>rte_gtp.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_gtp_hdr struct rte_gtp_psc_generic_hdr struct rte_gtp_psc_type0_hdr struct rte_gtp_psc_type1_hdr</p><h3>Macros</h3><pre><code>#define RTE_ETHER_GTP_HLEN (sizeof(struct rte_udp_hdr) + sizeof(struct rte_gtp_hdr))
#define RTE_GTP_TYPE_IPV4 0x40
#define RTE_GTP_TYPE_IPV6 0x60
#define RTE_GTPC_UDP_PORT 2123
#define RTE_GTPU_UDP_PORT 2152</code></pre><h2>Detailed Description</h2>
<p>GTP-related defines</p>
<p>Definition in file <b>rte_gtp.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_ETHER_GTP_HLEN (sizeof(struct <b>rte_udp_hdr</b>) + sizeof(struct <b>rte_gtp_hdr</b>))</h3>
<p>GTP header length</p>
<p>Definition at line <b>140</b> of file <b>rte_gtp.h</b>.</p> <h3>#define RTE_GTP_TYPE_IPV4 0x40</h3>
<p>GTP next protocol type IPv4</p>
<p>Definition at line <b>143</b> of file <b>rte_gtp.h</b>.</p> <h3>#define RTE_GTP_TYPE_IPV6 0x60</h3>
<p>GTP next protocol type IPv6</p>
<p>Definition at line <b>144</b> of file <b>rte_gtp.h</b>.</p> <h3>#define RTE_GTPC_UDP_PORT 2123</h3>
<p>GTP-C UDP destination port</p>
<p>Definition at line <b>146</b> of file <b>rte_gtp.h</b>.</p> <h3>#define RTE_GTPU_UDP_PORT 2152</h3>
<p>GTP-U UDP destination port</p>
<p>Definition at line <b>147</b> of file <b>rte_gtp.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
