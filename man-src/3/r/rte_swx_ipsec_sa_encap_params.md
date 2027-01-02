---
title: "rte_swx_ipsec_sa_encap_params(3)"
name: "rte_swx_ipsec_sa_encap_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ipsec_sa_encap_params/"
description: "rte_swx_ipsec_sa_encap_params"
---

<p>rte_swx_ipsec_sa_encap_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ipsec.h&gt;</code></pre><h3>Data Fields</h3><p>struct { uint32_t spi } esp int tunnel_mode int tunnel_ipv4 union { struct { struct in_addr src_addr struct in_addr dst_addr } ipv4 struct { struct rte_ipv6_addr src_addr struct rte_ipv6_addr dst_addr } ipv6 } tunnel</p><h2>Detailed Description</h2>
<p>IPsec protocol encapsulation parameters.</p>
<p>Definition at line <b>225</b> of file <b>rte_swx_ipsec.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t spi</h3>
<p>Security Parameters Index (SPI) field.</p>
<p>Definition at line <b>229</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct { ... } esp</h3>
<p>Encapsulating Security Payload (ESP) header.</p> <h3>int tunnel_mode</h3>
<p>Tunnel mode when non-zero, transport mode when zero.</p>
<p>Definition at line <b>233</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>int tunnel_ipv4</h3>
<p>Tunnel type: Non-zero for IPv4, zero for IPv6. Valid for tunnel mode only.</p>
<p>Definition at line <b>236</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct in_addr src_addr</h3>
<p>Source address.</p>
<p>Definition at line <b>243</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct in_addr dst_addr</h3>
<p>Destination address.</p>
<p>Definition at line <b>246</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct { ... } ipv4</h3>
<p>IPv4 header.</p> <h3>struct <b>rte_ipv6_addr</b> src_addr</h3>
<p>Source address.</p>
<p>Definition at line <b>252</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct <b>rte_ipv6_addr</b> dst_addr</h3>
<p>Destination address.</p>
<p>Definition at line <b>255</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct { ... } ipv6</h3>
<p>IPv6 header.</p> <h3>union { ... } tunnel</h3>
<p>Tunnel parameters. Valid for tunnel mode only.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
