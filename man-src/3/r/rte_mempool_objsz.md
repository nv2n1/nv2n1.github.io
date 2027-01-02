---
title: "rte_mempool_objsz(3)"
name: "rte_mempool_objsz"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_objsz/"
description: "rte_mempool_objsz"
---

<p>rte_mempool_objsz</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t elt_size uint32_t header_size uint32_t trailer_size uint32_t total_size</p><h2>Detailed Description</h2>
<p>A structure that stores the size of mempool elements.Maximum length of a memory pool's name.</p>
<p>Definition at line <b>119</b> of file <b>rte_mempool.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t elt_size</h3>
<p>Size of an element.</p>
<p>Definition at line <b>120</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t header_size</h3>
<p>Size of header (before elt).</p>
<p>Definition at line <b>121</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t trailer_size</h3>
<p>Size of trailer (after elt).</p>
<p>Definition at line <b>122</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t total_size</h3>
<p>Total size of an object (header + elt + trailer).</p>
<p>Definition at line <b>123</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
