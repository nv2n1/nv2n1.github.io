---
title: "rte_eth_representor_info(3)"
name: "rte_eth_representor_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_representor_info/"
description: "rte_eth_representor_info"
---

<p>rte_eth_representor_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t controller uint16_t pf uint32_t nb_ranges_alloc uint32_t nb_ranges struct rte_eth_representor_range ranges []</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>Ethernet device representor information</p>
<p>Definition at line <b>5773</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t controller</h3>
<p>Controller ID of caller device.</p>
<p>Definition at line <b>5774</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t pf</h3>
<p>Physical function ID of caller device.</p>
<p>Definition at line <b>5775</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t nb_ranges_alloc</h3>
<p>Size of the ranges array.</p>
<p>Definition at line <b>5776</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t nb_ranges</h3>
<p>Number of initialized ranges.</p>
<p>Definition at line <b>5777</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_representor_range</b> ranges[]</h3>
<p>Representor ID range.</p>
<p>Definition at line <b>5778</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
