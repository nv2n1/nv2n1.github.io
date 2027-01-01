---
title: "rte_eth_xstat_name(3)"
name: "rte_eth_xstat_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_xstat_name/"
description: "rte_eth_xstat_name"
---

<p>rte_eth_xstat_name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_ETH_XSTATS_NAME_SIZE]</p><h2>Detailed Description</h2>
<p>A name element for extended statistics.</p>

<p>An array of this structure is returned by <b>rte_eth_xstats_get_names()</b>. It lists the names of extended statistics for a PMD. The <i></i><b>rte_eth_xstat</b><i></i><b> structure references these names by their array index.</b></p>

<p>The xstats should follow a common naming scheme. Some names are standardized in rte_stats_strings. Examples:</p>
<ul> <li>rx_missed_errors</li> <li>tx_q3_bytes</li> <li>tx_size_128_to_255_packets</li>
</ul>
<p>Definition at line <b>1995</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_ETH_XSTATS_NAME_SIZE</b>]</h3>
<p>The statistic name.</p>
<p>Definition at line <b>1996</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
