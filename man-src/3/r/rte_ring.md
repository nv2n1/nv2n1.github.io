---
title: "rte_ring(3)"
name: "rte_ring"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring/"
description: "rte_ring"
---

<p>rte_ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ring_core.h&gt;</code></pre><h3>Data Structures</h3><p>union __rte_cache_aligned</p><h3>Data Fields</h3><p>char name [RTE_RING_NAMESIZE] int flags const struct rte_memzone * memzone uint32_t size uint32_t mask uint32_t capacity</p><h2>Detailed Description</h2>
<p>An RTE ring structure.</p>

<p>The producer and the consumer have a head and a tail index. The particularity of these index is that they are not between 0 and <b>size(ring)</b>-1. These indexes are between 0 and 2^32 -1, and we mask their value when we access the ring[] field. Thanks to this assumption, we can do subtractions between 2 index values in a modulo-32bit base: that's why the overflow of the indexes is not a problem.</p>
<p>Definition at line <b>116</b> of file <b>rte_ring_core.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_RING_NAMESIZE</b>]</h3>
<p>Name of the ring.</p>
<p>Definition at line <b>117</b> of file <b>rte_ring_core.h</b>.</p> <h3>int flags</h3>
<p>Flags supplied at creation.</p>
<p>Definition at line <b>119</b> of file <b>rte_ring_core.h</b>.</p> <h3>const struct <b>rte_memzone</b>* memzone</h3>
<p>Memzone, if any, containing the <b>rte_ring</b></p>
<p>Definition at line <b>120</b> of file <b>rte_ring_core.h</b>.</p> <h3>uint32_t size</h3>
<p>Size of ring.</p>
<p>Definition at line <b>122</b> of file <b>rte_ring_core.h</b>.</p> <h3>uint32_t mask</h3>
<p>Mask (size-1) of ring.</p>
<p>Definition at line <b>123</b> of file <b>rte_ring_core.h</b>.</p> <h3>uint32_t capacity</h3>
<p>Usable size of ring</p>
<p>Definition at line <b>124</b> of file <b>rte_ring_core.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
