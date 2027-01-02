---
title: "rte_vlan_hdr(3)"
name: "rte_vlan_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vlan_hdr/"
description: "rte_vlan_hdr"
---

<p>rte_vlan_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ether.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t vlan_tci rte_be16_t eth_proto</p><h2>Detailed Description</h2>
<p>Ethernet VLAN Header. Contains the 16-bit VLAN Tag Control Identifier and the Ethernet type of the encapsulated frame.</p>
<p>Definition at line <b>316</b> of file <b>rte_ether.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> vlan_tci</h3>
<p>Priority (3) + CFI (1) + Identifier Code (12)</p>
<p>Definition at line <b>317</b> of file <b>rte_ether.h</b>.</p> <h3><b>rte_be16_t</b> eth_proto</h3>
<p>Ethernet type of encapsulated frame.</p>
<p>Definition at line <b>318</b> of file <b>rte_ether.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
