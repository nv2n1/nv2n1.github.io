---
title: "rte_node_mbuf_overload_fields(3)"
name: "rte_node_mbuf_overload_fields"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_mbuf_overload_fields/"
description: "rte_node_mbuf_overload_fields"
---

<p>rte_node_mbuf_overload_fields</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_node_mbuf_dynfield.h&gt;</code></pre><h2>Detailed Description</h2>
<p>Node mbuf overloadable data.</p>

<p>Out-of-tree nodes can repurpose overloadable fields via rte_node_mbuf_overload_fields_get(mbuf). Overloadable fields are not preserved and typically can be used with-in two adjacent nodes in the graph.</p>
<p>Definition at line <b>48</b> of file <b>rte_node_mbuf_dynfield.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
