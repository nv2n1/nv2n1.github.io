---
title: "rte_pmd_cnxk_mempool_range_check_disable(3)"
name: "rte_pmd_cnxk_mempool_range_check_disable"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_mempool_range_check_disable/"
description: "rte_pmd_cnxk_mempool.h"
---

<p>rte_pmd_cnxk_mempool.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mbuf.h&gt;
#include &lt;rte_mempool.h&gt;</code></pre><h3>Functions</h3><pre><code>__rte_experimental int rte_pmd_cnxk_mempool_mbuf_exchange (struct rte_mbuf *m1, struct rte_mbuf *m2)
__rte_experimental int rte_pmd_cnxk_mempool_is_hwpool (struct rte_mempool *mp)
__rte_experimental int rte_pmd_cnxk_mempool_range_check_disable (struct rte_mempool *mp)</code></pre><h2>Detailed Description</h2>
<p>Marvell CNXK Mempool PMD specific functions.</p>
<p>Definition in file <b>rte_pmd_cnxk_mempool.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_pmd_cnxk_mempool_mbuf_exchange (struct <b>rte_mbuf</b> * m1, struct <b>rte_mbuf</b> * m2)</h3>
<p>Exchange mbufs between two mempools.</p>

<p><b>Parameters</b></p>
<p><i>m1</i> First mbuf
<br/>
<i>m2</i> Second mbuf</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise.</p> <h3>__rte_experimental int rte_pmd_cnxk_mempool_is_hwpool (struct <b>rte_mempool</b> * mp)</h3>
<p>Check whether a mempool is a hwpool.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> Mempool to check.</p>
<p><b>Returns</b></p>
<p>1 if mp is a hwpool, 0 otherwise.</p> <h3>__rte_experimental int rte_pmd_cnxk_mempool_range_check_disable (struct <b>rte_mempool</b> * mp)</h3>
<p>Disable buffer address range check on a mempool.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> Mempool to disable range check on.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
