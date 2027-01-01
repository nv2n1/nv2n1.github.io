---
title: "rte_eth_burst_mode(3)"
name: "rte_eth_burst_mode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_burst_mode/"
description: "rte_eth_burst_mode"
---

<p>rte_eth_burst_mode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t flags char info [RTE_ETH_BURST_MODE_INFO_SIZE]</p><h2>Detailed Description</h2>
<p>Ethernet device Rx/Tx queue packet burst mode information structure. Used to retrieve information about packet burst mode setting.</p>
<p>Definition at line <b>1957</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t flags</h3>
<p>The ORed values of RTE_ETH_BURST_FLAG_xxx</p>
<p>Definition at line <b>1958</b> of file <b>rte_ethdev.h</b>.</p> <h3>char info[<b>RTE_ETH_BURST_MODE_INFO_SIZE</b>]</h3>
<p>burst mode information</p>
<p>Definition at line <b>1961</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
