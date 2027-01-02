---
title: "rte_pktmbuf_pool_private(3)"
name: "rte_pktmbuf_pool_private"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pktmbuf_pool_private/"
description: "rte_pktmbuf_pool_private"
---

<p>rte_pktmbuf_pool_private</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mbuf.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t mbuf_data_room_size uint16_t mbuf_priv_size uint32_t flags</p><h2>Detailed Description</h2>
<p>Private data in case of pktmbuf pool.</p>

<p>A structure that contains some pktmbuf_pool-specific data that are appended after the mempool structure (in private data).</p>
<p>Definition at line <b>301</b> of file <b>rte_mbuf.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t mbuf_data_room_size</h3>
<p>Size of data space in each mbuf.</p>
<p>Definition at line <b>302</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t mbuf_priv_size</h3>
<p>Size of private area in each mbuf.</p>
<p>Definition at line <b>303</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint32_t flags</h3>
<p>reserved for future use.</p>
<p>Definition at line <b>304</b> of file <b>rte_mbuf.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
