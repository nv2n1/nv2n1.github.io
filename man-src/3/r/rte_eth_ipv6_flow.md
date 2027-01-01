---
title: "rte_eth_ipv6_flow(3)"
name: "rte_eth_ipv6_flow"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_ipv6_flow/"
description: "rte_eth_ipv6_flow"
---

<p>rte_eth_ipv6_flow</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t src_ip [4] uint32_t dst_ip [4] uint8_t tc uint8_t proto uint8_t hop_limits</p><h2>Detailed Description</h2>
<p>A structure used to define the input for IPV6 flow</p>
<p>Definition at line <b>201</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t src_ip[4]</h3>
<p>IPv6 source address in big endian.</p>
<p>Definition at line <b>202</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t dst_ip[4]</h3>
<p>IPv6 destination address in big endian.</p>
<p>Definition at line <b>203</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t tc</h3>
<p>Traffic class to match.</p>
<p>Definition at line <b>204</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t proto</h3>
<p>Protocol, next header to match.</p>
<p>Definition at line <b>205</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t hop_limits</h3>
<p>Hop limits to match.</p>
<p>Definition at line <b>206</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
