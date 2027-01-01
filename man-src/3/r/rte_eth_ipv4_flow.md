---
title: "rte_eth_ipv4_flow(3)"
name: "rte_eth_ipv4_flow"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_ipv4_flow/"
description: "rte_eth_ipv4_flow"
---

<p>rte_eth_ipv4_flow</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t src_ip uint32_t dst_ip uint8_t tos uint8_t ttl uint8_t proto</p><h2>Detailed Description</h2>
<p>A structure used to define the input for IPV4 flow</p>
<p>Definition at line <b>162</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t src_ip</h3>
<p>IPv4 source address in big endian.</p>
<p>Definition at line <b>163</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t dst_ip</h3>
<p>IPv4 destination address in big endian.</p>
<p>Definition at line <b>164</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t tos</h3>
<p>Type of service to match.</p>
<p>Definition at line <b>165</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t ttl</h3>
<p>Time to live to match.</p>
<p>Definition at line <b>166</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t proto</h3>
<p>Protocol, next header in big endian.</p>
<p>Definition at line <b>167</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
