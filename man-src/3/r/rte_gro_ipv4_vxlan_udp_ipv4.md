---
title: "RTE_GRO_IPV4_VXLAN_UDP_IPV4(3)"
name: "rte_gro_ipv4_vxlan_udp_ipv4"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gro_ipv4_vxlan_udp_ipv4/"
description: "rte_gro.h"
---

<p>rte_gro.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_mbuf.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_gro_param</p><h3>Macros</h3><pre><code>#define RTE_GRO_MAX_BURST_ITEM_NUM 128U
#define RTE_GRO_TYPE_MAX_NUM 64
#define RTE_GRO_TYPE_SUPPORT_NUM 2
#define RTE_GRO_TCP_IPV4 (1ULL &lt;&lt; RTE_GRO_TCP_IPV4_INDEX)
#define RTE_GRO_IPV4_VXLAN_TCP_IPV4 (1ULL &lt;&lt; RTE_GRO_IPV4_VXLAN_TCP_IPV4_INDEX)
#define RTE_GRO_UDP_IPV4 (1ULL &lt;&lt; RTE_GRO_UDP_IPV4_INDEX)
#define RTE_GRO_IPV4_VXLAN_UDP_IPV4 (1ULL &lt;&lt; RTE_GRO_IPV4_VXLAN_UDP_IPV4_INDEX)
#define RTE_GRO_TCP_IPV6 (1ULL &lt;&lt; RTE_GRO_TCP_IPV6_INDEX)</code></pre><h3>Functions</h3><pre><code>void * rte_gro_ctx_create (const struct rte_gro_param *param)
void rte_gro_ctx_destroy (void *ctx)
uint16_t rte_gro_reassemble_burst (struct rte_mbuf **pkts, uint16_t nb_pkts, const struct rte_gro_param *param)
uint16_t rte_gro_reassemble (struct rte_mbuf **pkts, uint16_t nb_pkts, void *ctx)
uint16_t rte_gro_timeout_flush (void *ctx, uint64_t timeout_cycles, uint64_t gro_types, struct rte_mbuf **out, uint16_t max_nb_out)
uint64_t rte_gro_get_pkt_count (void *ctx)</code></pre><h2>Detailed Description</h2>
<p>Interface to GRO library</p>
<p>Definition in file <b>rte_gro.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_GRO_MAX_BURST_ITEM_NUM 128U</h3>
<p>the max number of packets that <b>rte_gro_reassemble_burst()</b> can process in each invocation.</p>
<p>Definition at line <b>20</b> of file <b>rte_gro.h</b>.</p> <h3>#define RTE_GRO_TYPE_MAX_NUM 64</h3>
<p>the max number of supported GRO types</p>
<p>Definition at line <b>24</b> of file <b>rte_gro.h</b>.</p> <h3>#define RTE_GRO_TYPE_SUPPORT_NUM 2</h3>
<p>the number of currently supported GRO types</p>
<p>Definition at line <b>26</b> of file <b>rte_gro.h</b>.</p> <h3>#define RTE_GRO_TCP_IPV4 (1ULL &lt;&lt; RTE_GRO_TCP_IPV4_INDEX)</h3>
<p>TCP/IPv4 GRO flag</p>
<p>Definition at line <b>30</b> of file <b>rte_gro.h</b>.</p> <h3>#define RTE_GRO_IPV4_VXLAN_TCP_IPV4 (1ULL &lt;&lt; RTE_GRO_IPV4_VXLAN_TCP_IPV4_INDEX)</h3>
<p>VxLAN TCP/IPv4 GRO flag.</p>
<p>Definition at line <b>33</b> of file <b>rte_gro.h</b>.</p> <h3>#define RTE_GRO_UDP_IPV4 (1ULL &lt;&lt; RTE_GRO_UDP_IPV4_INDEX)</h3>
<p>UDP/IPv4 GRO flag</p>
<p>Definition at line <b>36</b> of file <b>rte_gro.h</b>.</p> <h3>#define RTE_GRO_IPV4_VXLAN_UDP_IPV4 (1ULL &lt;&lt; RTE_GRO_IPV4_VXLAN_UDP_IPV4_INDEX)</h3>
<p>VxLAN UDP/IPv4 GRO flag.</p>
<p>Definition at line <b>39</b> of file <b>rte_gro.h</b>.</p> <h3>#define RTE_GRO_TCP_IPV6 (1ULL &lt;&lt; RTE_GRO_TCP_IPV6_INDEX)</h3>
<p>TCP/IPv6 GRO flag.</p>
<p>Definition at line <b>42</b> of file <b>rte_gro.h</b>.</p> <h2>Function Documentation</h2> <h3>void * rte_gro_ctx_create (const struct <b>rte_gro_param</b> * param)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>This function create a GRO context object, which is used to merge packets in <b>rte_gro_reassemble()</b>.</p>

<p><b>Parameters</b></p>
<p><i>param</i> applications use it to pass needed parameters to create a GRO context object.</p>
<p><b>Returns</b></p>
<p>if create successfully, return a pointer which points to the GRO context object. Otherwise, return NULL.</p> <h3>void rte_gro_ctx_destroy (void * ctx)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>This function destroys a GRO context object.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> pointer points to a GRO context object.</p> <h3>uint16_t rte_gro_reassemble_burst (struct <b>rte_mbuf</b> ** pkts, uint16_t nb_pkts, const struct <b>rte_gro_param</b> * param)</h3>
<p>This is one of the main reassembly APIs, which merges numbers of packets at a time. It doesn't check if input packets have correct checksums and doesn't re-calculate checksums for merged packets. It assumes the packets are complete (i.e., MF==0 &amp;&amp; frag_off==0), when IP fragmentation is possible (i.e., DF==0). The GROed packets are returned as soon as the function finishes.</p>

<p><b>Parameters</b></p>
<p><i>pkts</i> Pointer array pointing to the packets to reassemble. Besides, it keeps MBUF addresses for the GROed packets.
<br/>
<i>nb_pkts</i> The number of packets to reassemble
<br/>
<i>param</i> Application-determined parameters for reassembling packets.</p>
<p><b>Returns</b></p>
<p>The number of packets after been GROed. If no packets are merged, the return value is equals to nb_pkts.</p> <h3>uint16_t rte_gro_reassemble (struct <b>rte_mbuf</b> ** pkts, uint16_t nb_pkts, void * ctx)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Reassembly function, which tries to merge input packets with the existed packets in the reassembly tables of a given GRO context. It doesn't check if input packets have correct checksums and doesn't re-calculate checksums for merged packets. Additionally, it assumes the packets are complete (i.e., MF==0 &amp;&amp; frag_off==0), when IP fragmentation is possible (i.e., DF==0).</p>

<p>If the input packets have invalid parameters (e.g. no data payload, unsupported GRO types), they are returned to applications. Otherwise, they are either merged or inserted into the table. Applications need to flush packets from the tables by flush API, if they want to get the GROed packets.</p>

<p><b>Parameters</b></p>
<p><i>pkts</i> Packets to reassemble. It's also used to store the unprocessed packets.
<br/>
<i>nb_pkts</i> The number of packets to reassemble
<br/>
<i>ctx</i> GRO context object pointer</p>
<p><b>Returns</b></p>
<p>The number of unprocessed packets.</p> <h3>uint16_t rte_gro_timeout_flush (void * ctx, uint64_t timeout_cycles, uint64_t gro_types, struct <b>rte_mbuf</b> ** out, uint16_t max_nb_out)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>This function flushes the timeout packets from the reassembly tables of desired GRO types. The max number of flushed packets is the element number of 'out'.</p>

<p>Additionally, the flushed packets may have incorrect checksums, since this function doesn't re-calculate checksums for merged packets.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> GRO context object pointer.
<br/>
<i>timeout_cycles</i> The max TTL for packets in reassembly tables, measured in nanosecond.
<br/>
<i>gro_types</i> This function flushes packets whose GRO types are specified by gro_types.
<br/>
<i>out</i> Pointer array used to keep flushed packets.
<br/>
<i>max_nb_out</i> The element number of 'out'. It's also the max number of timeout packets that can be flushed finally.</p>
<p><b>Returns</b></p>
<p>The number of flushed packets.</p> <h3>uint64_t rte_gro_get_pkt_count (void * ctx)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>This function returns the number of packets in all reassembly tables of a given GRO context.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> GRO context object pointer.</p>
<p><b>Returns</b></p>
<p>The number of packets in the tables.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
