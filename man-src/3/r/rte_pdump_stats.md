---
title: "rte_pdump_stats(3)"
name: "rte_pdump_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdump_stats/"
description: "rte_pdump_stats"
---

<p>rte_pdump_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pdump.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t accepted uint64_t filtered uint64_t nombuf uint64_t ringfull uint64_t reserved [4]</p><h2>Detailed Description</h2>
<p>A structure used to retrieve statistics from packet capture. The statistics are sum of both receive and transmit queues.</p>
<p>Definition at line <b>227</b> of file <b>rte_pdump.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t accepted</h3>
<p>Number of packets accepted by filter.</p>
<p>Definition at line <b>228</b> of file <b>rte_pdump.h</b>.</p> <h3>uint64_t filtered</h3>
<p>Number of packets rejected by filter.</p>
<p>Definition at line <b>229</b> of file <b>rte_pdump.h</b>.</p> <h3>uint64_t nombuf</h3>
<p>Number of mbuf allocation failures.</p>
<p>Definition at line <b>230</b> of file <b>rte_pdump.h</b>.</p> <h3>uint64_t ringfull</h3>
<p>Number of missed packets due to ring full.</p>
<p>Definition at line <b>231</b> of file <b>rte_pdump.h</b>.</p> <h3>uint64_t reserved[4]</h3>
<p>Reserved and pad to cache line</p>
<p>Definition at line <b>233</b> of file <b>rte_pdump.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
