---
title: "rte_ether_hdr(3)"
name: "rte_ether_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ether_hdr/"
description: "rte_ether_hdr"
---

<p>rte_ether_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ether.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_ether_addr dst_addr struct rte_ether_addr src_addr rte_be16_t ether_type</p><h2>Detailed Description</h2>
<p>Ethernet header: Contains the destination address, source address and frame type.</p>
<p>Definition at line <b>300</b> of file <b>rte_ether.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_ether_addr dst_addr</h3>
<p>Destination address.</p>
<p>Definition at line <b>301</b> of file <b>rte_ether.h</b>.</p> <h3>struct rte_ether_addr src_addr</h3>
<p>Source address.</p>
<p>Definition at line <b>302</b> of file <b>rte_ether.h</b>.</p> <h3><b>rte_be16_t</b> ether_type</h3>
<p>Frame type.</p>
<p>Definition at line <b>303</b> of file <b>rte_ether.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
