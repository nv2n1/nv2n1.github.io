---
title: "rte_pktmbuf_extmem(3)"
name: "rte_pktmbuf_extmem"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pktmbuf_extmem/"
description: "rte_pktmbuf_extmem"
---

<p>rte_pktmbuf_extmem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mbuf.h&gt;</code></pre><h3>Data Fields</h3><p>void * buf_ptr rte_iova_t buf_iova size_t buf_len uint16_t elt_size</p><h2>Detailed Description</h2>
<p>A structure that describes the pinned external buffer segment.</p>
<p>Definition at line <b>854</b> of file <b>rte_mbuf.h</b>.</p> <h2>Field Documentation</h2> <h3>void* buf_ptr</h3>
<p>The virtual address of data buffer.</p>
<p>Definition at line <b>855</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>rte_iova_t</b> buf_iova</h3>
<p>The IO address of the data buffer.</p>
<p>Definition at line <b>856</b> of file <b>rte_mbuf.h</b>.</p> <h3>size_t buf_len</h3>
<p>External buffer length in bytes.</p>
<p>Definition at line <b>857</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t elt_size</h3>
<p>mbuf element size in bytes.</p>
<p>Definition at line <b>858</b> of file <b>rte_mbuf.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
