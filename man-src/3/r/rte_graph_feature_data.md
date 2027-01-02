---
title: "rte_graph_feature_data(3)"
name: "rte_graph_feature_data"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_feature_data/"
description: "rte_graph_feature_data"
---

<p>rte_graph_feature_data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_graph_feature_arc_worker.h&gt;</code></pre><h3>Data Fields</h3><p>rte_edge_t next_edge uint16_t app_cookie rte_graph_feature_data_t next_feature_data</p><h2>Detailed Description</h2>
<p>Fast path feature data object</p>

<p>Used by fast path inline feature arc APIs Corresponding to <b>rte_graph_feature_data_t</b> It holds</p>
<ul> <li>edge to reach to next feature node</li> <li>next_feature_data corresponding to next enabled feature</li> <li>app_cookie set by application in <b>rte_graph_feature_enable()</b></li>
</ul>
<p>Definition at line <b>241</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_edge_t</b> next_edge</h3>
<p>edge from this feature node to next enabled feature node</p>
<p>Definition at line <b>243</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint16_t app_cookie</h3>
<p>app_cookie set by application in <b>rte_graph_feature_enable()</b> for current feature data</p>
<p>Definition at line <b>249</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3><b>rte_graph_feature_data_t</b> next_feature_data</h3>
<p>Next feature data from this feature data</p>
<p>Definition at line <b>252</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
