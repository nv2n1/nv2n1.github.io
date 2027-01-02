---
title: "rte_vhost_stat(3)"
name: "rte_vhost_stat"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vhost_stat/"
description: "rte_vhost_stat"
---

<p>rte_vhost_stat</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_vhost.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t id uint64_t value</p><h2>Detailed Description</h2>
<p>Vhost virtqueue statistics structure</p>

<p>This structure is used by <b>rte_vhost_vring_stats_get()</b> to provide virtqueue statistics to the calling application. It maps a name ID, corresponding to an index in the array returned by <b>rte_vhost_vring_stats_get_names()</b>, to a statistic value.</p>
<p>Definition at line <b>347</b> of file <b>rte_vhost.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t id</h3>
<p>The index in xstats name array.</p>
<p>Definition at line <b>348</b> of file <b>rte_vhost.h</b>.</p> <h3>uint64_t value</h3>
<p>The statistic counter value.</p>
<p>Definition at line <b>349</b> of file <b>rte_vhost.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
