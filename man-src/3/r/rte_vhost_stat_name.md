---
title: "rte_vhost_stat_name(3)"
name: "rte_vhost_stat_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vhost_stat_name/"
description: "rte_vhost_stat_name"
---

<p>rte_vhost_stat_name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_vhost.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_VHOST_STATS_NAME_SIZE]</p><h2>Detailed Description</h2>
<p>Vhost virtqueue statistic name element</p>

<p>This structure is used by <b>rte_vhost_vring_stats_get_names()</b> to provide virtqueue statistics names to the calling application.</p>
<p>Definition at line <b>358</b> of file <b>rte_vhost.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_VHOST_STATS_NAME_SIZE</b>]</h3>
<p>The statistic name.</p>
<p>Definition at line <b>359</b> of file <b>rte_vhost.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
