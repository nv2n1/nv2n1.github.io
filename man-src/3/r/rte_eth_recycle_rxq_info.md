---
title: "rte_eth_recycle_rxq_info(3)"
name: "rte_eth_recycle_rxq_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_recycle_rxq_info/"
description: "rte_eth_recycle_rxq_info"
---

<p>rte_eth_recycle_rxq_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mbuf ** mbuf_ring struct rte_mempool * mp uint16_t * refill_head uint16_t * receive_tail uint16_t mbuf_ring_size uint16_t refill_requirement</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>Ethernet device Rx queue information structure for recycling mbufs. Used to retrieve Rx queue information when Tx queue reusing mbufs and moving them into Rx mbuf ring.</p>
<p>Definition at line <b>1928</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mbuf</b>** mbuf_ring</h3>
<p>mbuf ring of Rx queue.</p>
<p>Definition at line <b>1929</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_mempool</b>* mp</h3>
<p>mempool of Rx queue.</p>
<p>Definition at line <b>1930</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t* refill_head</h3>
<p>head of Rx queue refilling mbufs.</p>
<p>Definition at line <b>1931</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t* receive_tail</h3>
<p>tail of Rx queue receiving pkts.</p>
<p>Definition at line <b>1932</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t mbuf_ring_size</h3>
<p>configured number of mbuf ring size.</p>
<p>Definition at line <b>1933</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t refill_requirement</h3>
<p>Requirement on mbuf refilling batch size of Rx mbuf ring. For some PMD drivers, the number of Rx mbuf ring refilling mbufs should be aligned with mbuf ring size, in order to simplify ring wrapping around. Value 0 means that PMD drivers have no requirement for this.</p>
<p>Definition at line <b>1941</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
