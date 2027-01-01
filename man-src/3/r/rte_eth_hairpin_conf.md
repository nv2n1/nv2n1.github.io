---
title: "rte_eth_hairpin_conf(3)"
name: "rte_eth_hairpin_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_hairpin_conf/"
description: "rte_eth_hairpin_conf"
---

<p>rte_eth_hairpin_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t peer_count:16 uint32_t tx_explicit:1 uint32_t manual_bind:1 uint32_t use_locked_device_memory:1 uint32_t use_rte_memory:1 uint32_t force_memory:1 uint32_t reserved:11</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>A structure used to configure hairpin binding.</p>
<p>Definition at line <b>1291</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t peer_count</h3>
<p>The number of peers.</p>
<p>Definition at line <b>1292</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t tx_explicit</h3>
<p>Explicit Tx flow rule mode. One hairpin pair of queues should have the same attribute.</p>

<ul> <li>When set, the user should be responsible for inserting the hairpin Tx part flows and removing them.</li> <li>When clear, the PMD will try to handle the Tx part of the flows, e.g., by splitting one flow into two parts.</li>
</ul>
<p>Definition at line <b>1303</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t manual_bind</h3>
<p>Manually bind hairpin queues. One hairpin pair of queues should have the same attribute.</p>

<ul> <li>When set, to enable hairpin, the user should call the hairpin bind function after all the queues are set up properly and the ports are started. Also, the hairpin unbind function should be called accordingly before stopping a port that with hairpin configured.</li> <li>When cleared, the PMD will try to enable the hairpin with the queues configured automatically during port start.</li>
</ul>
<p>Definition at line <b>1316</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t use_locked_device_memory</h3>
<p>Use locked device memory as a backing storage.</p>

<ul> <li>When set, PMD will attempt place descriptors and/or data buffers in dedicated device memory.</li> <li>When cleared, PMD will use default memory type as a backing storage. Please refer to PMD documentation for details.</li>
</ul>
<p>API user should check if PMD supports this configuration flag using</p>
<p><b>See also</b></p>
<p><b>rte_eth_dev_hairpin_capability_get</b>.</p>
<p>Definition at line <b>1329</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t use_rte_memory</h3>
<p>Use DPDK memory as backing storage.</p>

<ul> <li>When set, PMD will attempt place descriptors and/or data buffers in host memory managed by DPDK.</li> <li>When cleared, PMD will use default memory type as a backing storage. Please refer to PMD documentation for details.</li>
</ul>
<p>API user should check if PMD supports this configuration flag using</p>
<p><b>See also</b></p>
<p><b>rte_eth_dev_hairpin_capability_get</b>.</p>
<p>Definition at line <b>1342</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t force_memory</h3>
<p>Force usage of hairpin memory configuration.</p>

<ul> <li>When set, PMD will attempt to use specified memory settings. If resource allocation fails, then hairpin queue allocation will result in an error.</li> <li>When clear, PMD will attempt to use specified memory settings. If resource allocation fails, then PMD will retry allocation with default configuration.</li>
</ul>
<p>Definition at line <b>1354</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved bits.</p>
<p>Definition at line <b>1356</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
