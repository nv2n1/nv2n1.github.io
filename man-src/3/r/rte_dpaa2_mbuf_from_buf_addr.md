---
title: "rte_dpaa2_mbuf_from_buf_addr(3)"
name: "rte_dpaa2_mbuf_from_buf_addr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dpaa2_mbuf_from_buf_addr/"
description: "rte_dpaa2_mempool.h"
---

<p>rte_dpaa2_mempool.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_mempool.h&gt;</code></pre><h3>Functions</h3><pre><code>uint16_t rte_dpaa2_mbuf_pool_bpid (struct rte_mempool *mp)
struct rte_mbuf * rte_dpaa2_mbuf_from_buf_addr (struct rte_mempool *mp, void *buf_addr)
__rte_internal int rte_dpaa2_bpid_info_init (struct rte_mempool *mp)</code></pre><h2>Detailed Description</h2>
<p>NXP specific mempool related functions.</p>
<p>Definition in file <b>rte_dpaa2_mempool.h</b>.</p> <h2>Function Documentation</h2> <h3>uint16_t rte_dpaa2_mbuf_pool_bpid (struct <b>rte_mempool</b> * mp)</h3>
<p>Get BPID corresponding to the packet pool</p>

<p><b>Parameters</b></p>
<p><i>mp</i> memory pool</p>
<p><b>Returns</b></p>
<p>BPID of the buffer pool</p> <h3>struct <b>rte_mbuf</b> * rte_dpaa2_mbuf_from_buf_addr (struct <b>rte_mempool</b> * mp, void * buf_addr)</h3>
<p>Get MBUF from the corresponding 'buf_addr'</p>

<p><b>Parameters</b></p>
<p><i>mp</i> memory pool
<br/>
<i>buf_addr</i> The 'buf_addr' of the mbuf. This is the start buffer address of the packet buffer (mbuf).</p>
<p><b>Returns</b></p> <ul> <li>MBUF pointer for success</li> <li>NULL in case of error</li>
</ul> <h3>__rte_internal int rte_dpaa2_bpid_info_init (struct <b>rte_mempool</b> * mp)</h3>
<p>Initialize the rte_dpaa2_bpid_info In generial, it is called in the secondary process and mp has been created in the primary process.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> memory pool</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>(&lt;0) on failure.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
