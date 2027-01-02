---
title: "rte_vdpa_stat(3)"
name: "rte_vdpa_stat"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vdpa_stat/"
description: "rte_vdpa_stat"
---

<p>rte_vdpa_stat</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_vdpa.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t id uint64_t value</p><h2>Detailed Description</h2>
<p>A vDPA device statistic structure</p>

<p>This structure is used by rte_vdpa_stats_get() to provide statistics from the HW vDPA device.</p>

<p>It maps a name id, corresponding to an index in the array returned by rte_vdpa_get_stats_names, to a statistic value.</p>
<p>Definition at line <b>34</b> of file <b>rte_vdpa.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t id</h3>
<p>The index in stats name array</p>
<p>Definition at line <b>35</b> of file <b>rte_vdpa.h</b>.</p> <h3>uint64_t value</h3>
<p>The statistic counter value</p>
<p>Definition at line <b>36</b> of file <b>rte_vdpa.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
