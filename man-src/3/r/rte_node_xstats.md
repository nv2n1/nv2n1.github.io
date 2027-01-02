---
title: "rte_node_xstats(3)"
name: "rte_node_xstats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_xstats/"
description: "rte_node_xstats"
---

<p>rte_node_xstats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_graph.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t nb_xstats char xstat_desc [][RTE_NODE_XSTAT_DESC_SIZE]</p><h2>Detailed Description</h2>
<p>Structure defines the number of xstats a given node has and each xstat description.</p>
<p>Definition at line <b>485</b> of file <b>rte_graph.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t nb_xstats</h3>
<p>Number of xstats.</p>
<p>Definition at line <b>486</b> of file <b>rte_graph.h</b>.</p> <h3>char xstat_desc[][<b>RTE_NODE_XSTAT_DESC_SIZE</b>]</h3>
<p>Names of xstats.</p>
<p>Definition at line <b>487</b> of file <b>rte_graph.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
