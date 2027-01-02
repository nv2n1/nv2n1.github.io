---
title: "rte_mbuf_sched(3)"
name: "rte_mbuf_sched"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mbuf_sched/"
description: "rte_mbuf_sched"
---

<p>rte_mbuf_sched</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mbuf_core.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t queue_id uint8_t traffic_class uint8_t color uint16_t reserved</p><h2>Detailed Description</h2>
<p>Hierarchical scheduler</p>
<p>Definition at line <b>417</b> of file <b>rte_mbuf_core.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t queue_id</h3>
<p>Queue ID.</p>
<p>Definition at line <b>418</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t traffic_class</h3>
<p>Traffic class ID. Traffic class 0 is the highest priority traffic class.</p>
<p>Definition at line <b>419</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t color</h3>
<p>Color.</p>
<p><b>See also</b></p>
<p>enum <b>rte_color</b>.</p>
<p>Definition at line <b>423</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t reserved</h3>
<p>Reserved.</p>
<p>Definition at line <b>425</b> of file <b>rte_mbuf_core.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
