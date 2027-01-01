---
title: "rte_eth_rss_reta_entry64(3)"
name: "rte_eth_rss_reta_entry64"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_rss_reta_entry64/"
description: "rte_eth_rss_reta_entry64"
---

<p>rte_eth_rss_reta_entry64</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t mask uint16_t reta [RTE_ETH_RETA_GROUP_SIZE]</p><h2>Detailed Description</h2>
<p>A structure used to configure 64 entries of Redirection Table of the Receive Side Scaling (RSS) feature of an Ethernet port. To configure more than 64 entries supported by hardware, an array of this structure is needed.</p>
<p>Definition at line <b>933</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t mask</h3>
<p>Mask bits indicate which entries need to be updated/queried.</p>
<p>Definition at line <b>935</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t reta[RTE_ETH_RETA_GROUP_SIZE]</h3>
<p>Group of 64 redirection table entries.</p>
<p>Definition at line <b>937</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
