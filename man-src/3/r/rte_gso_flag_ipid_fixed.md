---
title: "RTE_GSO_FLAG_IPID_FIXED(3)"
name: "rte_gso_flag_ipid_fixed"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gso_flag_ipid_fixed/"
description: "rte_gso.h"
---

<p>rte_gso.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_mbuf.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_gso_ctx</p><h3>Macros</h3><pre><code>#define RTE_GSO_FLAG_IPID_FIXED (1ULL &lt;&lt; 0)</code></pre><h3>Functions</h3><pre><code>int rte_gso_segment (struct rte_mbuf *pkt, const struct rte_gso_ctx *ctx, struct rte_mbuf **pkts_out, uint16_t nb_pkts_out)</code></pre><h2>Detailed Description</h2>
<p>Interface to GSO library</p>
<p>Definition in file <b>rte_gso.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_GSO_FLAG_IPID_FIXED (1ULL &lt;&lt; 0)</h3>
<p>Use fixed IP ids for output GSO segments. Setting 0 indicates using incremental IP ids.</p>
<p>Definition at line <b>29</b> of file <b>rte_gso.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_gso_segment (struct <b>rte_mbuf</b> * pkt, const struct <b>rte_gso_ctx</b> * ctx, struct <b>rte_mbuf</b> ** pkts_out, uint16_t nb_pkts_out)</h3>
<p>Segmentation function, which supports processing of both single- and multi- MBUF packets.</p>

<p>Note that we refer to the packets that are segmented from the input packet as 'GSO segments'. <b>rte_gso_segment()</b> doesn't check if the input packet has correct checksums, and doesn't update checksums for output GSO segments. Additionally, it doesn't process IP fragment packets.</p>

<p>Before calling <b>rte_gso_segment()</b>, applications must set proper ol_flags for the packet. The GSO library uses the same macros as that of TSO. For example, set RTE_MBUF_F_TX_TCP_SEG and RTE_MBUF_F_TX_IPV4 in ol_flags to segment a TCP/IPv4 packet. If <b>rte_gso_segment()</b> succeeds, the RTE_MBUF_F_TX_TCP_SEG flag is removed for all GSO segments and the input packet.</p>

<p>Each of the newly-created GSO segments is organized as a two-segment MBUF, where the first segment is a standard MBUF, which stores a copy of packet header, and the second is an indirect MBUF which points to a section of data in the input packet. Since each GSO segment has multiple MBUFs (i.e. typically 2 MBUFs), the driver of the interface which the GSO segments are sent to should support transmission of multi-segment packets.</p>

<p>If the input packet is GSO'd, all the indirect segments are attached to the input packet.</p>

<p><b>rte_gso_segment()</b> will not free the input packet no matter whether it is GSO'd or not, the application should free it after calling <b>rte_gso_segment()</b>.</p>

<p>If the memory space in pkts_out or MBUF pools is insufficient, this function fails, and it returns (-1) * errno. Otherwise, GSO succeeds, and this function returns the number of output GSO segments filled in pkts_out.</p>

<p><b>Parameters</b></p>
<p><i>pkt</i> The packet mbuf to segment.
<br/>
<i>ctx</i> GSO context object pointer.
<br/>
<i>pkts_out</i> Pointer array used to store the MBUF addresses of output GSO segments, when <b>rte_gso_segment()</b> succeeds.
<br/>
<i>nb_pkts_out</i> The max number of items that pkts_out can keep.</p>
<p><b>Returns</b></p> <ul> <li>The number of GSO segments filled in pkts_out on success.</li> <li>Return 0 if it does not need to be GSO'd.</li> <li>Return -ENOMEM if run out of memory in MBUF pools.</li> <li>Return -ENOTSUP for protocols that can not be segmented.</li> <li>Return -EINVAL for invalid parameters.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
