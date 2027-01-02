---
title: "rte_mempool_memhdr(3)"
name: "rte_mempool_memhdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_memhdr/"
description: "rte_mempool_memhdr"
---

<p>rte_mempool_memhdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Public Member Functions</h3><p>RTE_STAILQ_ENTRY (rte_mempool_memhdr) next</p><h3>Data Fields</h3><p>struct rte_mempool * mp void * addr rte_iova_t iova size_t len rte_mempool_memchunk_free_cb_t * free_cb void * opaque</p><h2>Detailed Description</h2>
<p>Mempool objects memory header structure</p>

<p>The memory chunks where objects are stored. Each chunk is virtually and physically contiguous.</p>
<p>Definition at line <b>206</b> of file <b>rte_mempool.h</b>.</p> <h2>Member Function Documentation</h2> <h3>RTE_STAILQ_ENTRY (<b>rte_mempool_memhdr</b> )</h3>
<p>Next in list.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mempool</b>* mp</h3>
<p>The mempool owning the chunk</p>
<p>Definition at line <b>208</b> of file <b>rte_mempool.h</b>.</p> <h3>void* addr</h3>
<p>Virtual address of the chunk</p>
<p>Definition at line <b>209</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_iova_t</b> iova</h3>
<p>IO address of the chunk</p>
<p>Definition at line <b>210</b> of file <b>rte_mempool.h</b>.</p> <h3>size_t len</h3>
<p>length of the chunk</p>
<p>Definition at line <b>211</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_memchunk_free_cb_t</b>* free_cb</h3>
<p>Free callback</p>
<p>Definition at line <b>212</b> of file <b>rte_mempool.h</b>.</p> <h3>void* opaque</h3>
<p>Argument passed to the free callback</p>
<p>Definition at line <b>213</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
