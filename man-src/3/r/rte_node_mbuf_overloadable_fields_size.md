---
title: "RTE_NODE_MBUF_OVERLOADABLE_FIELDS_SIZE(3)"
name: "rte_node_mbuf_overloadable_fields_size"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_mbuf_overloadable_fields_size/"
description: "rte_node_mbuf_dynfield.h"
---

<p>rte_node_mbuf_dynfield.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_mbuf_dyn.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_node_mbuf_overload_fields struct rte_node_mbuf_dynfield</p><h3>Macros</h3><pre><code>#define RTE_NODE_MBUF_PERSISTENT_FIELDS_SIZE (0)
#define RTE_NODE_MBUF_OVERLOADABLE_FIELDS_SIZE (8)
#define RTE_NODE_MBUF_DYNFIELD_SIZE (RTE_NODE_MBUF_PERSISTENT_FIELDS_SIZE + RTE_NODE_MBUF_OVERLOADABLE_FIELDS_SIZE)</code></pre><h3>Typedefs</h3><pre><code>typedef struct rte_node_mbuf_overload_fields rte_node_mbuf_overload_fields_t
typedef struct rte_node_mbuf_dynfield rte_node_mbuf_dynfield_t</code></pre><h3>Functions</h3><pre><code>static __rte_experimental __rte_always_inline rte_node_mbuf_dynfield_t * rte_node_mbuf_dynfield_get (struct rte_mbuf *m, const int offset)
static __rte_experimental __rte_always_inline rte_node_mbuf_overload_fields_t * rte_node_mbuf_overload_fields_get (struct rte_mbuf *m, const int offset)
__rte_experimental int rte_node_mbuf_dynfield_register (void)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Defines rte_node specific mbuf dynamic field region [<b>rte_node_mbuf_dynfield_t</b>] which can be used by both DPDK built-in and out-of-tree nodes for storing per-mbuf fields for graph walk.</p>
<p>Definition in file <b>rte_node_mbuf_dynfield.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_NODE_MBUF_PERSISTENT_FIELDS_SIZE (0)</h3>
<p>Size of persistent mbuf fields</p>
<p>Definition at line <b>29</b> of file <b>rte_node_mbuf_dynfield.h</b>.</p> <h3>#define RTE_NODE_MBUF_OVERLOADABLE_FIELDS_SIZE (8)</h3>
<p>Size of overloadable mbuf fields</p>
<p>Definition at line <b>34</b> of file <b>rte_node_mbuf_dynfield.h</b>.</p> <h3>#define RTE_NODE_MBUF_DYNFIELD_SIZE (<b>RTE_NODE_MBUF_PERSISTENT_FIELDS_SIZE</b> + <b>RTE_NODE_MBUF_OVERLOADABLE_FIELDS_SIZE</b>)</h3>
<p>Size of node mbuf dynamic field</p>
<p>Definition at line <b>38</b> of file <b>rte_node_mbuf_dynfield.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> struct <b>rte_node_mbuf_overload_fields</b> <b>rte_node_mbuf_overload_fields_t</b></h3>
<p>Node mbuf overloadable data.</p>

<p>Out-of-tree nodes can repurpose overloadable fields via rte_node_mbuf_overload_fields_get(mbuf). Overloadable fields are not preserved and typically can be used with-in two adjacent nodes in the graph.</p> <h3><b>typedef</b> struct <b>rte_node_mbuf_dynfield</b> <b>rte_node_mbuf_dynfield_t</b></h3>
<p>rte_node specific mbuf dynamic field structure [<b>rte_node_mbuf_dynfield_t</b>]</p>

<p>It holds two types of fields:</p>
<dl> 
<dt>1.</dt> 
<dd>Persistent fields: Fields which are preserved across nodes during graph walk.</dd> 
<dt> •</dt> 
<dd>Eg: rx/tx interface etc</dd> 
<dt>2.</dt> 
<dd>Overloadable fields: Fields which can be repurposed by two adjacent nodes.</dd>
</dl> <h2>Function Documentation</h2> <h3>__rte_experimental <b>__rte_always_inline</b> <b>rte_node_mbuf_dynfield_t</b> * rte_node_mbuf_dynfield_get (struct <b>rte_mbuf</b> * m, const int offset) [static]</h3>
<p>For a given mbuf and dynamic offset, return pointer to <b>rte_node_mbuf_dynfield_t</b> *</p>

<p><b>Parameters</b></p>
<p><i>m</i> Mbuf
<br/>
<i>offset</i> Dynamic offset returned by <b>rte_node_mbuf_dynfield_register()</b></p>
<p><b>Returns</b></p>
<p>Pointer to node specific mbuf dynamic field structure</p>
<p>Definition at line <b>107</b> of file <b>rte_node_mbuf_dynfield.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> <b>rte_node_mbuf_overload_fields_t</b> * rte_node_mbuf_overload_fields_get (struct <b>rte_mbuf</b> * m, const int offset) [static]</h3>
<p>For a given mbuf and dynamic offset, return pointer to overloadable fields. Nodes can typecast returned pointer to reuse for their own purpose.</p>

<p><b>Parameters</b></p>
<p><i>m</i> Mbuf
<br/>
<i>offset</i> Dynamic offset returned by <b>rte_node_mbuf_dynfield_register()</b></p>
<p><b>Returns</b></p>
<p>Pointer to node mbuf overloadable fields</p>
<p>Definition at line <b>125</b> of file <b>rte_node_mbuf_dynfield.h</b>.</p> <h3>__rte_experimental int rte_node_mbuf_dynfield_register (void )</h3>
<p>Register rte_node specific common mbuf dynamic field region. Can be called in <b>rte_node_register()</b>-&gt;init() function to save offset in node-&gt;ctx</p>

<p>In process() function, node-&gt;ctx can be passed to</p>
<ul> <li>rte_node_mbuf_dynfield_get(mbuf, offset)</li> <li>rte_node_mbuf_overload_fields_get(mbuf, offset)</li>
</ul>
<p>Can be called multiple times by any number of nodes in init() function.</p>
<ul> <li>Very first call registers dynamic field and returns offset.</li> <li>Subsequent calls return same offset.</li>
</ul>
<p><b>Returns</b></p>
<p>&lt;0 on error: rte_errno set to one of:</p><dl> 
<dt>•</dt> 
<dd>ENOMEM - no memory &gt;=0 on success: dynamic field offset</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
