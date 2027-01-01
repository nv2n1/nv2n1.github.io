---
title: "rte_eth_tunnel_flow(3)"
name: "rte_eth_tunnel_flow"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_tunnel_flow/"
description: "rte_eth_tunnel_flow"
---

<p>rte_eth_tunnel_flow</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_fdir_tunnel_type tunnel_type uint32_t tunnel_id struct rte_ether_addr mac_addr</p><h2>Detailed Description</h2>
<p>A structure used to define the input for tunnel flow, now it's VxLAN or NVGRE</p>
<p>Definition at line <b>257</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_fdir_tunnel_type</b> tunnel_type</h3>
<p>Tunnel type to match.</p>
<p>Definition at line <b>258</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t tunnel_id</h3>
<p>Tunnel ID to match. TNI, VNI... in big endian.</p>
<p>Definition at line <b>260</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct rte_ether_addr mac_addr</h3>
<p>Mac address to match.</p>
<p>Definition at line <b>261</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
