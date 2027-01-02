---
title: "rte_node_mbuf_dynfield(3)"
name: "rte_node_mbuf_dynfield"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_mbuf_dynfield/"
description: "rte_node_mbuf_dynfield"
---

<p>rte_node_mbuf_dynfield</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_node_mbuf_dynfield.h&gt;</code></pre><h3>Data Fields</h3><p>rte_node_mbuf_overload_fields_t overloadable_data</p><h2>Detailed Description</h2>
<p>rte_node specific mbuf dynamic field structure [<b>rte_node_mbuf_dynfield_t</b>]</p>

<p>It holds two types of fields:</p>
<dl> 
<dt>1.</dt> 
<dd>Persistent fields: Fields which are preserved across nodes during graph walk.</dd> 
<dt> •</dt> 
<dd>Eg: rx/tx interface etc</dd> 
<dt>2.</dt> 
<dd>Overloadable fields: Fields which can be repurposed by two adjacent nodes.</dd>
</dl>
<p>Definition at line <b>71</b> of file <b>rte_node_mbuf_dynfield.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_node_mbuf_overload_fields_t</b> overloadable_data</h3>
<p>Overloadable mbuf fields across graph walk. Fields which can change.</p>

<p>Two adjacent nodes (producer, consumer) can use this memory region for sharing per-mbuf specific information. Once mbuf leaves a consumer node, this region can be repurposed by another sets of [producer, consumer] node.</p>

<p>In fast path, this region can be accessed by <b>rte_node_mbuf_overload_fields_get()</b>.</p>
<p>Definition at line <b>92</b> of file <b>rte_node_mbuf_dynfield.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
