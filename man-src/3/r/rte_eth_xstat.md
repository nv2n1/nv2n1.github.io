---
title: "rte_eth_xstat(3)"
name: "rte_eth_xstat"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_xstat/"
description: "rte_eth_xstat"
---

<p>rte_eth_xstat</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t id uint64_t value</p><h2>Detailed Description</h2>
<p>An Ethernet device extended statistic structure</p>

<p>This structure is used by <b>rte_eth_xstats_get()</b> to provide statistics that are not provided in the generic <i></i><b>rte_eth_stats</b><i></i><b> structure. It maps a name ID, corresponding to an index in the array returned by </b><b>rte_eth_xstats_get_names()</b><b>, to a statistic value.</b></p>
<p>Definition at line <b>1976</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t id</h3>
<p>The index in xstats name array.</p>
<p>Definition at line <b>1977</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t value</h3>
<p>The statistic counter value.</p>
<p>Definition at line <b>1978</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
