---
title: "rte_ipv6_frag_get_ipv6_fragment_header(3)"
name: "rte_ipv6_frag_get_ipv6_fragment_header"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipv6_frag_get_ipv6_fragment_header/"
description: "rte_ip_frag.h"
---

<p>rte_ip_frag.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_malloc.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_ip.h&gt;
#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ip_frag_death_row</p><h3>Macros</h3><pre><code>#define RTE_IP_FRAG_DEATH_ROW_LEN 32
#define RTE_IP_FRAG_DEATH_ROW_MBUF_LEN (RTE_IP_FRAG_DEATH_ROW_LEN * (RTE_LIBRTE_IP_FRAG_MAX_FRAG + 1))</code></pre><p>Obsolete macros, kept here for compatibility reasons. Will be deprecated/removed in future DPDK releases.</p><pre><code>#define IP_FRAG_DEATH_ROW_LEN RTE_IP_FRAG_DEATH_ROW_LEN
#define IP_FRAG_DEATH_ROW_MBUF_LEN RTE_IP_FRAG_DEATH_ROW_MBUF_LEN
#define ipv6_extension_fragment rte_ipv6_fragment_ext</code></pre><h3>Functions</h3><pre><code>struct rte_ip_frag_tbl * rte_ip_frag_table_create (uint32_t bucket_num, uint32_t bucket_entries, uint32_t max_entries, uint64_t max_cycles, int socket_id)
void rte_ip_frag_table_destroy (struct rte_ip_frag_tbl *tbl)
int32_t rte_ipv6_fragment_packet (struct rte_mbuf *pkt_in, struct rte_mbuf **pkts_out, uint16_t nb_pkts_out, uint16_t mtu_size, struct rte_mempool *pool_direct, struct rte_mempool *pool_indirect)
struct rte_mbuf * rte_ipv6_frag_reassemble_packet (struct rte_ip_frag_tbl *tbl, struct rte_ip_frag_death_row *dr, struct rte_mbuf *mb, uint64_t tms, struct rte_ipv6_hdr *ip_hdr, struct rte_ipv6_fragment_ext *frag_hdr)
static struct rte_ipv6_fragment_ext * rte_ipv6_frag_get_ipv6_fragment_header (struct rte_ipv6_hdr *hdr)
int32_t rte_ipv4_fragment_packet (struct rte_mbuf *pkt_in, struct rte_mbuf **pkts_out, uint16_t nb_pkts_out, uint16_t mtu_size, struct rte_mempool *pool_direct, struct rte_mempool *pool_indirect)
int32_t rte_ipv4_fragment_copy_nonseg_packet (struct rte_mbuf *pkt_in, struct rte_mbuf **pkts_out, uint16_t nb_pkts_out, uint16_t mtu_size, struct rte_mempool *pool_direct)
struct rte_mbuf * rte_ipv4_frag_reassemble_packet (struct rte_ip_frag_tbl *tbl, struct rte_ip_frag_death_row *dr, struct rte_mbuf *mb, uint64_t tms, struct rte_ipv4_hdr *ip_hdr)
static int rte_ipv4_frag_pkt_is_fragmented (const struct rte_ipv4_hdr *hdr)
void rte_ip_frag_free_death_row (struct rte_ip_frag_death_row *dr, uint32_t prefetch)
void rte_ip_frag_table_statistics_dump (FILE *f, const struct rte_ip_frag_tbl *tbl)
void rte_ip_frag_table_del_expired_entries (struct rte_ip_frag_tbl *tbl, struct rte_ip_frag_death_row *dr, uint64_t tms)</code></pre><h2>Detailed Description</h2>
<p>RTE IP Fragmentation and Reassembly</p>

<p>Implementation of IP packet fragmentation and reassembly.</p>
<p>Definition in file <b>rte_ip_frag.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_IP_FRAG_DEATH_ROW_LEN 32</h3>
<p>death row size (in packets)</p>
<p>Definition at line <b>31</b> of file <b>rte_ip_frag.h</b>.</p> <h3>#define RTE_IP_FRAG_DEATH_ROW_MBUF_LEN (<b>RTE_IP_FRAG_DEATH_ROW_LEN</b> * (RTE_LIBRTE_IP_FRAG_MAX_FRAG + 1))</h3>
<p>death row size in mbufs</p>
<p>Definition at line <b>34</b> of file <b>rte_ip_frag.h</b>.</p> <h3>#define IP_FRAG_DEATH_ROW_LEN <b>RTE_IP_FRAG_DEATH_ROW_LEN</b></h3>
<p>Obsolete</p>
<p>Definition at line <b>298</b> of file <b>rte_ip_frag.h</b>.</p> <h3>#define IP_FRAG_DEATH_ROW_MBUF_LEN <b>RTE_IP_FRAG_DEATH_ROW_MBUF_LEN</b></h3>
<p>Obsolete</p>
<p>Definition at line <b>300</b> of file <b>rte_ip_frag.h</b>.</p> <h3>#define ipv6_extension_fragment rte_ipv6_fragment_ext</h3>
<p>Obsolete</p>
<p>Definition at line <b>302</b> of file <b>rte_ip_frag.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_ip_frag_tbl * rte_ip_frag_table_create (uint32_t bucket_num, uint32_t bucket_entries, uint32_t max_entries, uint64_t max_cycles, int socket_id)</h3>
<p>Create a new IP fragmentation table.</p>

<p><b>Parameters</b></p>
<p><i>bucket_num</i> Number of buckets in the hash table.
<br/>
<i>bucket_entries</i> Number of entries per bucket (e.g. hash associativity). Should be power of two.
<br/>
<i>max_entries</i> Maximum number of entries that could be stored in the table. The value should be less or equal then bucket_num * bucket_entries.
<br/>
<i>max_cycles</i> Maximum TTL in cycles for each fragmented packet.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in the case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraints.</p>
<p><b>Returns</b></p>
<p>The pointer to the new allocated fragmentation table, on success. NULL on error.</p> <h3>void rte_ip_frag_table_destroy (struct rte_ip_frag_tbl * tbl)</h3>
<p>Free allocated IP fragmentation table.</p>

<p><b>Parameters</b></p>
<p><i>tbl</i> Fragmentation table to free.</p> <h3>int32_t rte_ipv6_fragment_packet (struct <b>rte_mbuf</b> * pkt_in, struct <b>rte_mbuf</b> ** pkts_out, uint16_t nb_pkts_out, uint16_t mtu_size, struct <b>rte_mempool</b> * pool_direct, struct <b>rte_mempool</b> * pool_indirect)</h3>
<p>This function implements the fragmentation of IPv6 packets.</p>

<p><b>Parameters</b></p>
<p><i>pkt_in</i> The input packet.
<br/>
<i>pkts_out</i> Array storing the output fragments.
<br/>
<i>nb_pkts_out</i> Number of fragments.
<br/>
<i>mtu_size</i> Size in bytes of the Maximum Transfer Unit (MTU) for the outgoing IPv6 datagrams. This value includes the size of the IPv6 header.
<br/>
<i>pool_direct</i> MBUF pool used for allocating direct buffers for the output fragments.
<br/>
<i>pool_indirect</i> MBUF pool used for allocating indirect buffers for the output fragments.</p>
<p><b>Returns</b></p>
<p>Upon successful completion - number of output fragments placed in the pkts_out array. Otherwise - (-1) * errno.</p> <h3>struct <b>rte_mbuf</b> * rte_ipv6_frag_reassemble_packet (struct rte_ip_frag_tbl * tbl, struct <b>rte_ip_frag_death_row</b> * dr, struct <b>rte_mbuf</b> * mb, uint64_t tms, struct rte_ipv6_hdr * ip_hdr, struct rte_ipv6_fragment_ext * frag_hdr)</h3>
<p>This function implements reassembly of fragmented IPv6 packets. Incoming mbuf should have its l2_len/l3_len fields setup correctly.</p>

<p><b>Parameters</b></p>
<p><i>tbl</i> Table where to lookup/add the fragmented packet.
<br/>
<i>dr</i> Death row to free buffers to
<br/>
<i>mb</i> Incoming mbuf with IPv6 fragment.
<br/>
<i>tms</i> Fragment arrival timestamp.
<br/>
<i>ip_hdr</i> Pointer to the IPv6 header.
<br/>
<i>frag_hdr</i> Pointer to the IPv6 fragment extension header.</p>
<p><b>Returns</b></p>
<p>Pointer to mbuf for reassembled packet, or NULL if:</p><ul> <li>an error occurred.</li> <li>not all fragments of the packet are collected yet.</li>
</ul> <h3>struct rte_ipv6_fragment_ext * rte_ipv6_frag_get_ipv6_fragment_header (struct rte_ipv6_hdr * hdr) [inline], [static]</h3>
<p>Return a pointer to the packet's fragment header, if found. It only looks at the extension header that's right after the fixed IPv6 header, and doesn't follow the whole chain of extension headers.</p>

<p><b>Parameters</b></p>
<p><i>hdr</i> Pointer to the IPv6 header.</p>
<p><b>Returns</b></p>
<p>Pointer to the IPv6 fragment extension header, or NULL if it's not present.</p>
<p>Definition at line <b>143</b> of file <b>rte_ip_frag.h</b>.</p> <h3>int32_t rte_ipv4_fragment_packet (struct <b>rte_mbuf</b> * pkt_in, struct <b>rte_mbuf</b> ** pkts_out, uint16_t nb_pkts_out, uint16_t mtu_size, struct <b>rte_mempool</b> * pool_direct, struct <b>rte_mempool</b> * pool_indirect)</h3>
<p>IPv4 fragmentation.</p>

<p>This function implements the fragmentation of IPv4 packets.</p>

<p><b>Parameters</b></p>
<p><i>pkt_in</i> The input packet.
<br/>
<i>pkts_out</i> Array storing the output fragments.
<br/>
<i>nb_pkts_out</i> Number of fragments.
<br/>
<i>mtu_size</i> Size in bytes of the Maximum Transfer Unit (MTU) for the outgoing IPv4 datagrams. This value includes the size of the IPv4 header.
<br/>
<i>pool_direct</i> MBUF pool used for allocating direct buffers for the output fragments.
<br/>
<i>pool_indirect</i> MBUF pool used for allocating indirect buffers for the output fragments.</p>
<p><b>Returns</b></p>
<p>Upon successful completion - number of output fragments placed in the pkts_out array. Otherwise - (-1) * errno.</p> <h3>int32_t rte_ipv4_fragment_copy_nonseg_packet (struct <b>rte_mbuf</b> * pkt_in, struct <b>rte_mbuf</b> ** pkts_out, uint16_t nb_pkts_out, uint16_t mtu_size, struct <b>rte_mempool</b> * pool_direct)</h3>
<p>IPv4 fragmentation by copy.</p>

<p>This function implements the fragmentation of IPv4 packets by copy non-segmented mbuf. This function is mainly used to adapt Tx MBUF_FAST_FREE offload. MBUF_FAST_FREE: Device supports optimization for fast release of mbufs. When set, application must guarantee that per-queue all mbufs comes from the same mempool, has refcnt = 1, direct and non-segmented.</p>

<p><b>Parameters</b></p>
<p><i>pkt_in</i> The input packet.
<br/>
<i>pkts_out</i> Array storing the output fragments.
<br/>
<i>nb_pkts_out</i> Number of fragments.
<br/>
<i>mtu_size</i> Size in bytes of the Maximum Transfer Unit (MTU) for the outgoing IPv4 datagrams. This value includes the size of the IPv4 header.
<br/>
<i>pool_direct</i> MBUF pool used for allocating direct buffers for the output fragments.</p>
<p><b>Returns</b></p>
<p>Upon successful completion - number of output fragments placed in the pkts_out array. Otherwise - (-1) * errno.</p> <h3>struct <b>rte_mbuf</b> * rte_ipv4_frag_reassemble_packet (struct rte_ip_frag_tbl * tbl, struct <b>rte_ip_frag_death_row</b> * dr, struct <b>rte_mbuf</b> * mb, uint64_t tms, struct rte_ipv4_hdr * ip_hdr)</h3>
<p>This function implements reassembly of fragmented IPv4 packets. Incoming mbufs should have its l2_len/l3_len fields setup correctly.</p>

<p><b>Parameters</b></p>
<p><i>tbl</i> Table where to lookup/add the fragmented packet.
<br/>
<i>dr</i> Death row to free buffers to
<br/>
<i>mb</i> Incoming mbuf with IPv4 fragment.
<br/>
<i>tms</i> Fragment arrival timestamp.
<br/>
<i>ip_hdr</i> Pointer to the IPV4 header inside the fragment.</p>
<p><b>Returns</b></p>
<p>Pointer to mbuf for reassembled packet, or NULL if:</p><ul> <li>an error occurred.</li> <li>not all fragments of the packet are collected yet.</li>
</ul> <h3>int rte_ipv4_frag_pkt_is_fragmented (const struct rte_ipv4_hdr * hdr) [inline], [static]</h3>
<p>Check if the IPv4 packet is fragmented</p>

<p><b>Parameters</b></p>
<p><i>hdr</i> IPv4 header of the packet</p>
<p><b>Returns</b></p>
<p>1 if fragmented, 0 if not fragmented</p>
<p>Definition at line <b>246</b> of file <b>rte_ip_frag.h</b>.</p> <h3>void rte_ip_frag_free_death_row (struct <b>rte_ip_frag_death_row</b> * dr, uint32_t prefetch)</h3>
<p>Free mbufs on a given death row.</p>

<p><b>Parameters</b></p>
<p><i>dr</i> Death row to free mbufs in.
<br/>
<i>prefetch</i> How many buffers to prefetch before freeing.</p> <h3>void rte_ip_frag_table_statistics_dump (FILE * f, const struct rte_ip_frag_tbl * tbl)</h3>
<p>Dump fragmentation table statistics to file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> File to dump statistics to
<br/>
<i>tbl</i> Fragmentation table to dump statistics from</p> <h3>void rte_ip_frag_table_del_expired_entries (struct rte_ip_frag_tbl * tbl, struct <b>rte_ip_frag_death_row</b> * dr, uint64_t tms)</h3>
<p>Delete expired fragments</p>

<p><b>Parameters</b></p>
<p><i>tbl</i> Table to delete expired fragments from
<br/>
<i>dr</i> Death row to free buffers to
<br/>
<i>tms</i> Current timestamp</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
