---
title: "rte_vdpa_stat_name(3)"
name: "rte_vdpa_stat_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vdpa_stat_name/"
description: "rte_vdpa_stat_name"
---

<p>rte_vdpa_stat_name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_vdpa.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_VDPA_STATS_NAME_SIZE]</p><h2>Detailed Description</h2>
<p>A name element for statistics</p>

<p>An array of this structure is returned by rte_vdpa_get_stats_names It lists the names of extended statistics for a PMD. The <b>rte_vdpa_stat</b> structure references these names by their array index</p>
<p>Definition at line <b>46</b> of file <b>rte_vdpa.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_VDPA_STATS_NAME_SIZE</b>]</h3>
<p>The statistic name</p>
<p>Definition at line <b>47</b> of file <b>rte_vdpa.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
