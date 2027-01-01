---
title: "rte_feature_arc_main(3)"
name: "rte_feature_arc_main"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_feature_arc_main/"
description: "rte_feature_arc_main"
---

<p>rte_feature_arc_main</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_graph_feature_arc_worker.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t num_feature_arcs uint32_t max_feature_arcs int arc_mbuf_dyn_offset uintptr_t feature_arcs []</p><h2>Detailed Description</h2>
<p>Feature arc main object</p>

<p>Holds all feature arcs created by application</p>
<p>Definition at line <b>213</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t num_feature_arcs</h3>
<p>number of feature arcs created by application</p>
<p>Definition at line <b>215</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint32_t max_feature_arcs</h3>
<p>max features arcs allowed</p>
<p>Definition at line <b>218</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>int arc_mbuf_dyn_offset</h3>
<p>arc_mbuf_dyn_offset for saving feature arc specific mbuf dynfield offset.</p>

<p>See <b>rte_graph_feature_arc_mbuf_dynfields_get()</b> for more details</p>
<p>Definition at line <b>225</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uintptr_t feature_arcs[]</h3>
<p>Pointer to all feature arcs</p>
<p>Definition at line <b>228</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
