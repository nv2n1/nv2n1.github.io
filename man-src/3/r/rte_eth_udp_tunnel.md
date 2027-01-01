---
title: "rte_eth_udp_tunnel(3)"
name: "rte_eth_udp_tunnel"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_udp_tunnel/"
description: "rte_eth_udp_tunnel"
---

<p>rte_eth_udp_tunnel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t udp_port uint8_t prot_type</p><h2>Detailed Description</h2>
<p>UDP tunneling configuration.</p>

<p>Used to configure the classifier of a device, associating an UDP port with a type of tunnel.</p>

<p>Some NICs may need such configuration to properly parse a tunnel with any standard or custom UDP port.</p>
<p>Definition at line <b>1518</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t udp_port</h3>
<p>UDP port used for the tunnel.</p>
<p>Definition at line <b>1519</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t prot_type</h3>
<p>Tunnel type.</p>
<p><b>See also</b></p>
<p><b>rte_eth_tunnel_type</b></p>
<p>Definition at line <b>1520</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
