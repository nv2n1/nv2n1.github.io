---
title: "rte_flow_item_ipv6(3)"
name: "rte_flow_item_ipv6"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_ipv6/"
description: "rte_flow_item_ipv6"
---

<p>rte_flow_item_ipv6</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_ipv6_hdr hdr uint32_t has_hop_ext:1 uint32_t has_route_ext:1 uint32_t has_frag_ext:1 uint32_t has_auth_ext:1 uint32_t has_esp_ext:1 uint32_t has_dest_ext:1 uint32_t has_mobil_ext:1 uint32_t has_hip_ext:1 uint32_t has_shim6_ext:1 uint32_t reserved:23</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_IPV6.</p>

<p>Matches an IPv6 header.</p>

<p>Dedicated flags indicate if header contains specific extension headers.</p>
<p>Definition at line <b>980</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_ipv6_hdr hdr</h3>
<p>IPv6 header definition.</p>
<p>Definition at line <b>981</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_hop_ext</h3>
<p>Header contains Hop-by-Hop Options extension header.</p>
<p>Definition at line <b>983</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_route_ext</h3>
<p>Header contains Routing extension header.</p>
<p>Definition at line <b>985</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_frag_ext</h3>
<p>Header contains Fragment extension header.</p>
<p>Definition at line <b>987</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_auth_ext</h3>
<p>Header contains Authentication extension header.</p>
<p>Definition at line <b>989</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_esp_ext</h3>
<p>Header contains Encapsulation Security Payload extension header.</p>
<p>Definition at line <b>991</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_dest_ext</h3>
<p>Header contains Destination Options extension header.</p>
<p>Definition at line <b>993</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_mobil_ext</h3>
<p>Header contains Mobility extension header.</p>
<p>Definition at line <b>995</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_hip_ext</h3>
<p>Header contains Host Identity Protocol extension header.</p>
<p>Definition at line <b>997</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t has_shim6_ext</h3>
<p>Header contains Shim6 Protocol extension header.</p>
<p>Definition at line <b>999</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved for future extension headers, must be zero.</p>
<p>Definition at line <b>1001</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
