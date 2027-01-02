---
title: "rte_mempool_objhdr(3)"
name: "rte_mempool_objhdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_objhdr/"
description: "rte_mempool_objhdr"
---

<p>rte_mempool_objhdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Public Member Functions</h3><p>RTE_STAILQ_ENTRY (rte_mempool_objhdr) next</p><h3>Data Fields</h3><p>struct rte_mempool * mp rte_iova_t iova</p><h2>Detailed Description</h2>
<p>Mempool object header structure</p>

<p>Each object stored in mempools are prefixed by this header structure, it allows to retrieve the mempool pointer from the object and to iterate on all objects attached to a mempool. When debug is enabled, a cookie is also added in this structure preventing corruptions and double-frees.</p>
<p>Definition at line <b>153</b> of file <b>rte_mempool.h</b>.</p> <h2>Member Function Documentation</h2> <h3>RTE_STAILQ_ENTRY (<b>rte_mempool_objhdr</b> )</h3>
<p>Next in list.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mempool</b>* mp</h3>
<p>The mempool owning the object.</p>
<p>Definition at line <b>155</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_iova_t</b> iova</h3>
<p>IO address of the object.</p>
<p>Definition at line <b>156</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
