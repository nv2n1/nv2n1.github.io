---
title: "rte_eth_stats(3)"
name: "rte_eth_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_stats/"
description: "rte_eth_stats"
---

<p>rte_eth_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t ipackets uint64_t opackets uint64_t ibytes uint64_t obytes uint64_t imissed uint64_t ierrors uint64_t oerrors uint64_t rx_nombuf</p><h2>Detailed Description</h2>
<p>A structure used to retrieve statistics for an Ethernet port. Not all statistics fields in struct <b>rte_eth_stats</b> are supported by any type of network interface card (NIC). If any statistics field is not supported, its value is 0. All byte-related statistics do not include Ethernet FCS regardless of whether these bytes have been delivered to the application (see RTE_ETH_RX_OFFLOAD_KEEP_CRC).</p>
<p>Definition at line <b>262</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t ipackets</h3>
<p>Total number of successfully received packets.</p>
<p>Definition at line <b>263</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t opackets</h3>
<p>Total number of successfully transmitted packets.</p>
<p>Definition at line <b>264</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t ibytes</h3>
<p>Total number of successfully received bytes.</p>
<p>Definition at line <b>265</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t obytes</h3>
<p>Total number of successfully transmitted bytes.</p>
<p>Definition at line <b>266</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t imissed</h3>
<p>Total of Rx packets dropped by the HW, because there are no available buffer (i.e. Rx queues are full).</p>
<p>Definition at line <b>271</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t ierrors</h3>
<p>Total number of erroneous received packets.</p>
<p>Definition at line <b>272</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t oerrors</h3>
<p>Total number of failed transmitted packets.</p>
<p>Definition at line <b>273</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t rx_nombuf</h3>
<p>Total number of Rx mbuf allocation failures.</p>
<p>Definition at line <b>274</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
