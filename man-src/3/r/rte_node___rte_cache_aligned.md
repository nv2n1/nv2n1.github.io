---
title: "rte_node___rte_cache_aligned(3)"
name: "rte_node___rte_cache_aligned"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node___rte_cache_aligned/"
description: "rte_node::__rte_cache_aligned"
---

<p>rte_node::__rte_cache_aligned</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_graph_worker_common.h&gt;</code></pre><h3>Data Fields</h3><p>union { }; uint16_t size uint16_t idx rte_graph_off_t off uint64_t total_cycles uint64_t total_calls uint64_t total_objs struct rte_node * nodes []</p><h2>Detailed Description</h2>
<p>Fast path area cache line 2.</p>
<p>Definition at line <b>124</b> of file <b>rte_graph_worker_common.h</b>.</p> <h2>Field Documentation</h2> <h3>union { ... }</h3>
<p>Node Context.</p> <h3>uint16_t size</h3>
<p>Total number of objects available.</p>
<p>Definition at line <b>133</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>uint16_t idx</h3>
<p>Number of objects used.</p>
<p>Definition at line <b>134</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3><b>rte_graph_off_t</b> off</h3>
<p>Offset of node in the graph reel.</p>
<p>Definition at line <b>135</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>uint64_t total_cycles</h3>
<p>Cycles spent in this node.</p>
<p>Definition at line <b>136</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>uint64_t total_calls</h3>
<p>Calls done to this node.</p>
<p>Definition at line <b>137</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>uint64_t total_objs</h3>
<p>Objects processed by this node.</p>
<p>Definition at line <b>138</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>void** objs</h3>
<p>Array of object pointers.</p>
<p>Definition at line <b>140</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3><b>rte_node_process_t</b> process</h3>
<p>Process function.</p>
<p>Definition at line <b>144</b> of file <b>rte_graph_worker_common.h</b>.</p> <h3>struct rte_node* nodes[]</h3>
<p>Next nodes.</p>
<p>Definition at line <b>147</b> of file <b>rte_graph_worker_common.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
