---
title: "rte_metric_name(3)"
name: "rte_metric_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_metric_name/"
description: "rte_metric_name"
---

<p>rte_metric_name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_metrics.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_METRICS_MAX_NAME_LEN]</p><h2>Detailed Description</h2>
<p>A name-key lookup for metrics.</p>

<p>An array of this structure is returned by <b>rte_metrics_get_names()</b>. The struct <b>rte_metric_value</b> references these names via their array index.</p>
<p>Definition at line <b>54</b> of file <b>rte_metrics.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_METRICS_MAX_NAME_LEN</b>]</h3>
<p>String describing metric</p>
<p>Definition at line <b>56</b> of file <b>rte_metrics.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
