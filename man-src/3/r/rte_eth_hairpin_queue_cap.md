---
title: "rte_eth_hairpin_queue_cap(3)"
name: "rte_eth_hairpin_queue_cap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_hairpin_queue_cap/"
description: "rte_eth_hairpin_queue_cap"
---

<p>rte_eth_hairpin_queue_cap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t locked_device_memory:1 uint32_t rte_memory:1 uint32_t reserved:30</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>A structure used to return the Tx or Rx hairpin queue capabilities.</p>
<p>Definition at line <b>1238</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t locked_device_memory</h3>
<p>When set, PMD supports placing descriptors and/or data buffers in dedicated device memory.</p>
<p>Definition at line <b>1243</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t rte_memory</h3>
<p>When set, PMD supports placing descriptors and/or data buffers in host memory managed by DPDK.</p>
<p>Definition at line <b>1249</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>1251</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
