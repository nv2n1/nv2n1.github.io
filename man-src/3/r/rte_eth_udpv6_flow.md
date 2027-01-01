---
title: "rte_eth_udpv6_flow(3)"
name: "rte_eth_udpv6_flow"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_udpv6_flow/"
description: "rte_eth_udpv6_flow"
---

<p>rte_eth_udpv6_flow</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_eth_ipv6_flow ip uint16_t src_port uint16_t dst_port</p><h2>Detailed Description</h2>
<p>A structure used to define the input for IPV6 UDP flow</p>
<p>Definition at line <b>212</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_eth_ipv6_flow</b> ip</h3>
<p>IPv6 fields to match.</p>
<p>Definition at line <b>213</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t src_port</h3>
<p>UDP source port in big endian.</p>
<p>Definition at line <b>214</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t dst_port</h3>
<p>UDP destination port in big endian.</p>
<p>Definition at line <b>215</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
