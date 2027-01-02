---
title: "rte_ring_headtail(3)"
name: "rte_ring_headtail"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring_headtail/"
description: "rte_ring_headtail"
---

<p>rte_ring_headtail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ring_core.h&gt;</code></pre><h3>Public Member Functions</h3><p>volatile (uint32_t) head volatile (uint32_t) tail</p><h2>Detailed Description</h2>
<p>structures to hold a pair of head/tail values and other metadata. Depending on sync_type format of that structure might be different, but offset for <i>sync_type</i> and <i>tail</i> values should remain the same.</p>
<p>Definition at line <b>65</b> of file <b>rte_ring_core.h</b>.</p> <h2>Member Function Documentation</h2> <h3>volatile (uint32_t )</h3>
<p>prod/consumer head.</p> <h3>volatile (uint32_t )</h3>
<p>prod/consumer tail.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_ring_sync_type</b> sync_type</h3>
<p>sync type of prod/cons</p>
<p>Definition at line <b>70</b> of file <b>rte_ring_core.h</b>.</p> <h3>uint32_t single</h3>
<p>deprecated - True if single prod/cons</p>
<p>Definition at line <b>72</b> of file <b>rte_ring_core.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
