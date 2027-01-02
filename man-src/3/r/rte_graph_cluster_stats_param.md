---
title: "rte_graph_cluster_stats_param(3)"
name: "rte_graph_cluster_stats_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_cluster_stats_param/"
description: "rte_graph_cluster_stats_param"
---

<p>rte_graph_cluster_stats_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_graph.h&gt;</code></pre><h3>Data Fields</h3><p>int socket_id rte_graph_cluster_stats_cb_t fn uint16_t nb_graph_patterns const char ** graph_patterns</p><h2>Detailed Description</h2>
<p>Structure to hold configuration parameters for graph cluster stats create.</p>

<p><b>See also</b></p>
<p><b>rte_graph_cluster_stats_create()</b></p>
<p>Definition at line <b>196</b> of file <b>rte_graph.h</b>.</p> <h2>Field Documentation</h2> <h3>int socket_id</h3>
<p>Socket id where memory is allocated</p>
<p>Definition at line <b>197</b> of file <b>rte_graph.h</b>.</p> <h3><b>rte_graph_cluster_stats_cb_t</b> fn</h3>
<p>Stats print callback function. NULL value allowed, in that case, default print stat function used.</p>
<p>Definition at line <b>199</b> of file <b>rte_graph.h</b>.</p> <h3>FILE* f</h3>
<p>File pointer to dump the stats when fn == NULL.</p>
<p>Definition at line <b>205</b> of file <b>rte_graph.h</b>.</p> <h3>uint16_t nb_graph_patterns</h3>
<p>Number of graph patterns.</p>
<p>Definition at line <b>207</b> of file <b>rte_graph.h</b>.</p> <h3>const char** graph_patterns</h3>
<p>Array of graph patterns based on shell pattern.</p>
<p>Definition at line <b>208</b> of file <b>rte_graph.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
