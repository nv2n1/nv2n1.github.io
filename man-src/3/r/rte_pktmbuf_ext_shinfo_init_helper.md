---
title: "rte_pktmbuf_ext_shinfo_init_helper(3)"
name: "rte_pktmbuf_ext_shinfo_init_helper"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pktmbuf_ext_shinfo_init_helper/"
description: "rte_mbuf.h"
---

<p>rte_mbuf.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_mempool.h&gt;
#include &lt;rte_prefetch.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_mbuf_ptype.h&gt;
#include &lt;rte_mbuf_core.h&gt;
#include &lt;rte_mbuf_history.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pktmbuf_pool_private struct rte_pktmbuf_extmem</p><h3>Macros</h3><pre><code>#define RTE_PKTMBUF_POOL_F_PINNED_EXT_BUF (1 &lt;&lt; 0)
#define RTE_MBUF_HAS_PINNED_EXTBUF(mb)
#define __rte_mbuf_raw_sanity_check_mp(m, mp)
#define __rte_mbuf_sanity_check(m, is_h)
#define RTE_MBUF_PREFETCH_TO_FREE(m)
#define __rte_mbuf_raw_sanity_check(m)
#define MBUF_RAW_ALLOC_CHECK(m)
#define rte_pktmbuf_detach_extbuf(m)
#define rte_pktmbuf_pkt_len(m)
#define rte_pktmbuf_data_len(m)</code></pre><h3>Functions</h3><pre><code>const char * rte_get_rx_ol_flag_name (uint64_t mask)
int rte_get_rx_ol_flag_list (uint64_t mask, char *buf, size_t buflen)
const char * rte_get_tx_ol_flag_name (uint64_t mask)
int rte_get_tx_ol_flag_list (uint64_t mask, char *buf, size_t buflen)
static void rte_mbuf_prefetch_part1 (struct rte_mbuf *m)
static void rte_mbuf_prefetch_part2 (struct rte_mbuf *m)
static uint16_t rte_pktmbuf_priv_size (struct rte_mempool *mp)
static rte_iova_t rte_mbuf_iova_get (const struct rte_mbuf *m)
static void rte_mbuf_iova_set (struct rte_mbuf *m, rte_iova_t iova)
static rte_iova_t rte_mbuf_data_iova (const struct rte_mbuf *mb)
static rte_iova_t rte_mbuf_data_iova_default (const struct rte_mbuf *mb)
static struct rte_mbuf * rte_mbuf_from_indirect (struct rte_mbuf *mi)
static char * rte_mbuf_buf_addr (struct rte_mbuf *mb, struct rte_mempool *mp)
static char * rte_mbuf_data_addr_default (struct rte_mbuf *mb)
static char * rte_mbuf_to_baddr (struct rte_mbuf *md)
static void * rte_mbuf_to_priv (struct rte_mbuf *m)
static uint32_t rte_pktmbuf_priv_flags (struct rte_mempool *mp)
static uint16_t rte_mbuf_refcnt_update (struct rte_mbuf *m, int16_t value)
static uint16_t rte_mbuf_refcnt_read (const struct rte_mbuf *m)
static void rte_mbuf_refcnt_set (struct rte_mbuf *m, uint16_t new_value)
static uint16_t rte_mbuf_ext_refcnt_read (const struct rte_mbuf_ext_shared_info *shinfo)
static void rte_mbuf_ext_refcnt_set (struct rte_mbuf_ext_shared_info *shinfo, uint16_t new_value)
static uint16_t rte_mbuf_ext_refcnt_update (struct rte_mbuf_ext_shared_info *shinfo, int16_t value)
void rte_mbuf_raw_sanity_check (const struct rte_mbuf *m, const struct rte_mempool *mp)
int rte_mbuf_raw_check (const struct rte_mbuf *m, const struct rte_mempool *mp, const char **reason)
void rte_mbuf_sanity_check (const struct rte_mbuf *m, int is_header)
int rte_mbuf_check (const struct rte_mbuf *m, int is_header, const char **reason)
static struct rte_mbuf * rte_mbuf_raw_alloc (struct rte_mempool *mp)
static __rte_always_inline int rte_mbuf_raw_alloc_bulk (struct rte_mempool *mp, struct rte_mbuf **mbufs, unsigned int count)
static __rte_always_inline void rte_mbuf_raw_free (struct rte_mbuf *m)
static __rte_always_inline void rte_mbuf_raw_free_bulk (struct rte_mempool *mp, struct rte_mbuf **mbufs, unsigned int count)
void rte_pktmbuf_init (struct rte_mempool *mp, void *opaque_arg, void *m, unsigned i)
void rte_pktmbuf_pool_init (struct rte_mempool *mp, void *opaque_arg)
struct rte_mempool * rte_pktmbuf_pool_create (const char *name, unsigned n, unsigned cache_size, uint16_t priv_size, uint16_t data_room_size, int socket_id)
struct rte_mempool * rte_pktmbuf_pool_create_by_ops (const char *name, unsigned int n, unsigned int cache_size, uint16_t priv_size, uint16_t data_room_size, int socket_id, const char *ops_name)
struct rte_mempool * rte_pktmbuf_pool_create_extbuf (const char *name, unsigned int n, unsigned int cache_size, uint16_t priv_size, uint16_t data_room_size, int socket_id, const struct rte_pktmbuf_extmem *ext_mem, unsigned int ext_num)
static uint16_t rte_pktmbuf_data_room_size (struct rte_mempool *mp)
static void rte_pktmbuf_reset_headroom (struct rte_mbuf *m)
static void rte_mbuf_raw_reset_bulk (struct rte_mempool *mp, struct rte_mbuf **mbufs, unsigned int count)
static void rte_pktmbuf_reset (struct rte_mbuf *m)
static struct rte_mbuf * rte_pktmbuf_alloc (struct rte_mempool *mp)
static int rte_pktmbuf_alloc_bulk (struct rte_mempool *pool, struct rte_mbuf **mbufs, unsigned count)
static struct rte_mbuf_ext_shared_info * rte_pktmbuf_ext_shinfo_init_helper (void *buf_addr, uint16_t *buf_len, rte_mbuf_extbuf_free_callback_t free_cb, void *fcb_opaque)
static void rte_pktmbuf_attach_extbuf (struct rte_mbuf *m, void *buf_addr, rte_iova_t buf_iova, uint16_t buf_len, struct rte_mbuf_ext_shared_info *shinfo)
static void rte_mbuf_dynfield_copy (struct rte_mbuf *mdst, const struct rte_mbuf *msrc)
static void rte_pktmbuf_attach (struct rte_mbuf *mi, struct rte_mbuf *m)
static void rte_pktmbuf_detach (struct rte_mbuf *m)
static __rte_always_inline struct rte_mbuf * rte_pktmbuf_prefree_seg (struct rte_mbuf *m)
static __rte_always_inline void rte_pktmbuf_free_seg (struct rte_mbuf *m)
static void rte_pktmbuf_free (struct rte_mbuf *m)
void rte_pktmbuf_free_bulk (struct rte_mbuf **mbufs, unsigned int count)
struct rte_mbuf * rte_pktmbuf_clone (struct rte_mbuf *md, struct rte_mempool *mp)
struct rte_mbuf * rte_pktmbuf_copy (const struct rte_mbuf *m, struct rte_mempool *mp, uint32_t offset, uint32_t length)
static void rte_pktmbuf_refcnt_update (struct rte_mbuf *m, int16_t v)
static uint16_t rte_pktmbuf_headroom (const struct rte_mbuf *m)
static uint16_t rte_pktmbuf_tailroom (const struct rte_mbuf *m)
static struct rte_mbuf * rte_pktmbuf_lastseg (struct rte_mbuf *m)
static char * rte_pktmbuf_prepend (struct rte_mbuf *m, uint16_t len)
static char * rte_pktmbuf_append (struct rte_mbuf *m, uint16_t len)
static char * rte_pktmbuf_adj (struct rte_mbuf *m, uint16_t len)
static int rte_pktmbuf_trim (struct rte_mbuf *m, uint16_t len)
static int rte_pktmbuf_is_contiguous (const struct rte_mbuf *m)
static const void * rte_pktmbuf_read (const struct rte_mbuf *m, uint32_t off, uint32_t len, void *buf)
static int rte_pktmbuf_chain (struct rte_mbuf *head, struct rte_mbuf *tail)
static __rte_always_inline uint64_t rte_mbuf_tx_offload (uint64_t il2, uint64_t il3, uint64_t il4, uint64_t tso, uint64_t ol3, uint64_t ol2, uint64_t unused)
static int rte_validate_tx_offload (const struct rte_mbuf *m)
static int rte_pktmbuf_linearize (struct rte_mbuf *mbuf)
void rte_pktmbuf_dump (FILE *f, const struct rte_mbuf *m, unsigned dump_len)
static uint32_t rte_mbuf_sched_queue_get (const struct rte_mbuf *m)
static uint8_t rte_mbuf_sched_traffic_class_get (const struct rte_mbuf *m)
static uint8_t rte_mbuf_sched_color_get (const struct rte_mbuf *m)
static void rte_mbuf_sched_get (const struct rte_mbuf *m, uint32_t *queue_id, uint8_t *traffic_class, uint8_t *color)
static void rte_mbuf_sched_queue_set (struct rte_mbuf *m, uint32_t queue_id)
static void rte_mbuf_sched_traffic_class_set (struct rte_mbuf *m, uint8_t traffic_class)
static void rte_mbuf_sched_color_set (struct rte_mbuf *m, uint8_t color)
static void rte_mbuf_sched_set (struct rte_mbuf *m, uint32_t queue_id, uint8_t traffic_class, uint8_t color)</code></pre><h2>Detailed Description</h2>
<p>RTE Mbuf</p>

<p>The mbuf library provides the ability to create and destroy buffers that may be used by the RTE application to store message buffers. The message buffers are stored in a mempool, using the RTE mempool library.</p>

<p>The preferred way to create a mbuf pool is to use <b>rte_pktmbuf_pool_create()</b>. However, in some situations, an application may want to have more control (ex: populate the pool with specific memory), in this case it is possible to use functions from <b>rte_mempool</b>. See how <b>rte_pktmbuf_pool_create()</b> is implemented for details.</p>

<p>This library provides an API to allocate/free packet mbufs, which are used to carry network packets.</p>

<p>To understand the concepts of packet buffers or mbufs, you should read &quot;TCP/IP Illustrated, Volume 2: The Implementation,Addison-Wesley, 1995, ISBN 0-201-63354-X from Richard Stevens&quot; http://www.kohala.com/start/tcpipiv2.html</p>
<p>Definition in file <b>rte_mbuf.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PKTMBUF_POOL_F_PINNED_EXT_BUF (1 &lt;&lt; 0)</h3>
<p>When set, pktmbuf mempool will hold only mbufs with pinned external buffer. The external buffer will be attached to the mbuf at the memory pool creation and will never be detached by the mbuf free calls. mbuf should not contain any room for data after the mbuf structure.</p>
<p>Definition at line <b>330</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define RTE_MBUF_HAS_PINNED_EXTBUF( mb)</h3>
<p><b>Value:</b></p>
<pre>    (rte_pktmbuf_priv_flags(mb-&gt;pool) &amp; RTE_PKTMBUF_POOL_F_PINNED_EXT_BUF)</pre>

<p>Returns non zero if given mbuf has a pinned external buffer, or zero otherwise. The pinned external buffer is allocated at pool creation time and should not be freed on mbuf freeing.</p>

<p>External buffer is a user-provided anonymous buffer.</p>
<p>Definition at line <b>339</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define __rte_mbuf_raw_sanity_check_mp( m, mp)</h3>
<p><b>Value:</b></p>
<pre>rte_mbuf_raw_sanity_check(m, mp)</pre>

<p>Check reinitialized mbuf type in debug mode.</p>
<p>Definition at line <b>345</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define __rte_mbuf_sanity_check( m, is_h)</h3>
<p><b>Value:</b></p>
<pre>rte_mbuf_sanity_check(m, is_h)</pre>

<p>Check mbuf type in debug mode.</p>
<p>Definition at line <b>347</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define RTE_MBUF_PREFETCH_TO_FREE( m)</h3>
<p><b>Value:</b></p>
<pre>    do {       \
    if ((m) != NULL)                        \
        rte_prefetch0(m);               \
} while (0)</pre>

<p>Mbuf prefetch</p>
<p>Definition at line <b>514</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define __rte_mbuf_raw_sanity_check( m)</h3>
<p><b>Value:</b></p>
<pre>__rte_mbuf_raw_sanity_check_mp(m, NULL)</pre>

<p>For backwards compatibility.</p>
<p>Definition at line <b>598</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define MBUF_RAW_ALLOC_CHECK( m)</h3>
<p><b>Value:</b></p>
<pre>__rte_mbuf_raw_sanity_check_mp(m, NULL)</pre>

<p>For backwards compatibility.</p>
<p>Definition at line <b>601</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define rte_pktmbuf_detach_extbuf( m)</h3>
<p><b>Value:</b></p>
<pre>rte_pktmbuf_detach(m)</pre>

<p>Detach the external buffer attached to a mbuf, same as <b>rte_pktmbuf_detach()</b><b></b></p>

<p><b>Parameters</b></p>
<p><i>m</i> The mbuf having external buffer.</p>
<p>Definition at line <b>1223</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define rte_pktmbuf_pkt_len( m)</h3>
<p><b>Value:</b></p>
<pre>((m)-&gt;pkt_len)</pre>

<p>A macro that returns the length of the packet.</p>

<p>The value can be read or assigned.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p>Definition at line <b>1658</b> of file <b>rte_mbuf.h</b>.</p> <h3>#define rte_pktmbuf_data_len( m)</h3>
<p><b>Value:</b></p>
<pre>((m)-&gt;data_len)</pre>

<p>A macro that returns the length of the segment.</p>

<p>The value can be read or assigned.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p>Definition at line <b>1668</b> of file <b>rte_mbuf.h</b>.</p> <h2>Function Documentation</h2> <h3>const char * rte_get_rx_ol_flag_name (uint64_t mask)</h3>
<p>Get the name of a RX offload flag</p>

<p><b>Parameters</b></p>
<p><i>mask</i> The mask describing the flag.</p>
<p><b>Returns</b></p>
<p>The name of this flag, or NULL if it's not a valid RX flag.</p> <h3>int rte_get_rx_ol_flag_list (uint64_t mask, char * buf, size_t buflen)</h3>
<p>Dump the list of RX offload flags in a buffer</p>

<p><b>Parameters</b></p>
<p><i>mask</i> The mask describing the RX flags.
<br/>
<i>buf</i> The output buffer.
<br/>
<i>buflen</i> The length of the buffer.</p>
<p><b>Returns</b></p>
<p>0 on success, (-1) on error.</p> <h3>const char * rte_get_tx_ol_flag_name (uint64_t mask)</h3>
<p>Get the name of a TX offload flag</p>

<p><b>Parameters</b></p>
<p><i>mask</i> The mask describing the flag. Usually only one bit must be set. Several bits can be given if they belong to the same mask. Ex: RTE_MBUF_F_TX_L4_MASK.</p>
<p><b>Returns</b></p>
<p>The name of this flag, or NULL if it's not a valid TX flag.</p> <h3>int rte_get_tx_ol_flag_list (uint64_t mask, char * buf, size_t buflen)</h3>
<p>Dump the list of TX offload flags in a buffer</p>

<p><b>Parameters</b></p>
<p><i>mask</i> The mask describing the TX flags.
<br/>
<i>buf</i> The output buffer.
<br/>
<i>buflen</i> The length of the buffer.</p>
<p><b>Returns</b></p>
<p>0 on success, (-1) on error.</p> <h3>void rte_mbuf_prefetch_part1 (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Prefetch the first part of the mbuf</p>

<p>The first 64 bytes of the mbuf corresponds to fields that are used early in the receive path. If the cache line of the architecture is higher than 64B, the second part will also be prefetched.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.</p>
<p>Definition at line <b>111</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_prefetch_part2 (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Prefetch the second part of the mbuf</p>

<p>The next 64 bytes of the mbuf corresponds to fields that are used in the transmit path. If the cache line of the architecture is higher than 64B, this function does nothing as it is expected that the full mbuf is already in cache.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.</p>
<p>Definition at line <b>128</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t rte_pktmbuf_priv_size (struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Get the application private size of mbufs stored in a pktmbuf_pool</p>

<p>The private size of mbuf is a zone located between the <b>rte_mbuf</b> structure and the data buffer where an application can store data associated to a packet.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> The packet mbuf pool.</p>
<p><b>Returns</b></p>
<p>The private size of mbufs stored in this mempool.</p>
<p>Definition at line <b>941</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>rte_iova_t</b> rte_mbuf_iova_get (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Get the IOVA address of the mbuf data buffer.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.</p>
<p><b>Returns</b></p>
<p>The IOVA address of the mbuf.</p>
<p>Definition at line <b>149</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_iova_set (struct <b>rte_mbuf</b> * m, <b>rte_iova_t</b> iova) [inline], [static]</h3>
<p>Set the IOVA address of the mbuf data buffer.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.
<br/>
<i>iova</i> Value to set as IOVA address of the mbuf.</p>
<p>Definition at line <b>167</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>rte_iova_t</b> rte_mbuf_data_iova (const struct <b>rte_mbuf</b> * mb) [inline], [static]</h3>
<p>Return the IO address of the beginning of the mbuf data</p>

<p><b>Parameters</b></p>
<p><i>mb</i> The pointer to the mbuf.</p>
<p><b>Returns</b></p>
<p>The IO address of the beginning of the mbuf data</p>
<p>Definition at line <b>186</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>rte_iova_t</b> rte_mbuf_data_iova_default (const struct <b>rte_mbuf</b> * mb) [inline], [static]</h3>
<p>Return the default IO address of the beginning of the mbuf data</p>

<p>This function is used by drivers in their receive function, as it returns the location where data should be written by the NIC, taking the default headroom in account.</p>

<p><b>Parameters</b></p>
<p><i>mb</i> The pointer to the mbuf.</p>
<p><b>Returns</b></p>
<p>The IO address of the beginning of the mbuf data</p>
<p>Definition at line <b>204</b> of file <b>rte_mbuf.h</b>.</p> <h3>struct <b>rte_mbuf</b> * rte_mbuf_from_indirect (struct <b>rte_mbuf</b> * mi) [inline], [static]</h3>
<p>Return the mbuf owning the data buffer address of an indirect mbuf.</p>

<p><b>Parameters</b></p>
<p><i>mi</i> The pointer to the indirect mbuf.</p>
<p><b>Returns</b></p>
<p>The address of the direct mbuf corresponding to buffer_addr.</p>
<p>Definition at line <b>218</b> of file <b>rte_mbuf.h</b>.</p> <h3>char * rte_mbuf_buf_addr (struct <b>rte_mbuf</b> * mb, struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Return address of buffer embedded in the given mbuf.</p>

<p>The return value shall be same as mb-&gt;buf_addr if the mbuf is already initialized and direct. However, this API is useful if mempool of the mbuf is already known because it doesn't need to access mbuf contents in order to get the mempool pointer.</p>

<p><b>Parameters</b></p>
<p><i>mb</i> The pointer to the mbuf.
<br/>
<i>mp</i> The pointer to the mempool of the mbuf.</p>
<p><b>Returns</b></p>
<p>The pointer of the mbuf buffer.</p>
<p>Definition at line <b>239</b> of file <b>rte_mbuf.h</b>.</p> <h3>char * rte_mbuf_data_addr_default (struct <b>rte_mbuf</b> * mb) [inline], [static]</h3>
<p>Return the default address of the beginning of the mbuf data.</p>

<p><b>Parameters</b></p>
<p><i>mb</i> The pointer to the mbuf.</p>
<p><b>Returns</b></p>
<p>The pointer of the beginning of the mbuf data.</p>
<p>Definition at line <b>253</b> of file <b>rte_mbuf.h</b>.</p> <h3>char * rte_mbuf_to_baddr (struct <b>rte_mbuf</b> * md) [inline], [static]</h3>
<p>Return address of buffer embedded in the given mbuf.</p>

<p><b>Note</b></p>
<p>: Accessing mempool pointer of a mbuf is expensive because the pointer is stored in the 2nd cache line of mbuf. If mempool is known, it is better not to reference the mempool pointer in mbuf but calling <b>rte_mbuf_buf_addr()</b> would be more efficient.</p>
<p><b>Parameters</b></p>
<p><i>md</i> The pointer to the mbuf.</p>
<p><b>Returns</b></p>
<p>The address of the data buffer owned by the mbuf.</p>
<p>Definition at line <b>272</b> of file <b>rte_mbuf.h</b>.</p> <h3>void * rte_mbuf_to_priv (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Return the starting address of the private data area embedded in the given mbuf.</p>

<p>Note that no check is made to ensure that a private data area actually exists in the supplied mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.</p>
<p><b>Returns</b></p>
<p>The starting address of the private data area of the given mbuf.</p>
<p>Definition at line <b>290</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint32_t rte_pktmbuf_priv_flags (struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Return the flags from private data in an mempool structure.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p>
<p><b>Returns</b></p>
<p>The flags from the private data structure.</p>
<p>Definition at line <b>316</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t rte_mbuf_refcnt_update (struct <b>rte_mbuf</b> * m, int16_t value) [inline], [static]</h3>
<p>Adds given value to an mbuf's refcnt and returns its new value.</p>
<p>Definition at line <b>434</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t rte_mbuf_refcnt_read (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Reads the value of an mbuf's refcnt.</p>
<p>Definition at line <b>443</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_refcnt_set (struct <b>rte_mbuf</b> * m, uint16_t new_value) [inline], [static]</h3>
<p>Sets an mbuf's refcnt to the defined value.</p>
<p>Definition at line <b>452</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t rte_mbuf_ext_refcnt_read (const struct <b>rte_mbuf_ext_shared_info</b> * shinfo) [inline], [static]</h3>
<p>Reads the refcnt of an external buffer.</p>

<p><b>Parameters</b></p>
<p><i>shinfo</i> Shared data of the external buffer.</p>
<p><b>Returns</b></p>
<p>Reference count number.</p>
<p>Definition at line <b>468</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_ext_refcnt_set (struct <b>rte_mbuf_ext_shared_info</b> * shinfo, uint16_t new_value) [inline], [static]</h3>
<p>Set refcnt of an external buffer.</p>

<p><b>Parameters</b></p>
<p><i>shinfo</i> Shared data of the external buffer.
<br/>
<i>new_value</i> Value set</p>
<p>Definition at line <b>482</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t rte_mbuf_ext_refcnt_update (struct <b>rte_mbuf_ext_shared_info</b> * shinfo, int16_t value) [inline], [static]</h3>
<p>Add given value to refcnt of an external buffer and return its new value.</p>

<p><b>Parameters</b></p>
<p><i>shinfo</i> Shared data of the external buffer.
<br/>
<i>value</i> Value to add/subtract</p>
<p><b>Returns</b></p>
<p>Updated value</p>
<p>Definition at line <b>500</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_raw_sanity_check (const struct <b>rte_mbuf</b> * m, const struct <b>rte_mempool</b> * mp)</h3>
<p>Sanity checks on a reinitialized mbuf.</p>

<p>Check the consistency of the given reinitialized mbuf. The function will cause a panic if corruption is detected.</p>

<p>Check that the mbuf is properly reinitialized (refcnt=1, next=NULL, nb_segs=1), as done by <b>rte_pktmbuf_prefree_seg()</b>.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The mbuf to be checked.
<br/>
<i>mp</i> The mempool to which the mbuf belongs. NULL if unknown, not to be checked.</p> <h3>int rte_mbuf_raw_check (const struct <b>rte_mbuf</b> * m, const struct <b>rte_mempool</b> * mp, const char ** reason)</h3>
<p>Sanity checks on a reinitialized mbuf.</p>

<p>Almost like <b>rte_mbuf_raw_sanity_check()</b>, but this function gives the reason if corruption is detected rather than panic.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The mbuf to be checked.
<br/>
<i>mp</i> The mempool to which the mbuf belongs. NULL if unknown, not to be checked.
<br/>
<i>reason</i> A reference to a string pointer where to store the reason why a mbuf is considered invalid.</p>
<p><b>Returns</b></p> <ul> <li>0 if no issue has been found, reason is left untouched.</li> <li>-1 if a problem is detected, reason then points to a string describing the reason why the mbuf is deemed invalid.</li>
</ul> <h3>void rte_mbuf_sanity_check (const struct <b>rte_mbuf</b> * m, int is_header)</h3>
<p>Sanity checks on an mbuf.</p>

<p>Check the consistency of the given mbuf. The function will cause a panic if corruption is detected.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The mbuf to be checked.
<br/>
<i>is_header</i> True if the mbuf is a packet header, false if it is a sub-segment of a packet (in this case, some fields like nb_segs are not checked)</p> <h3>int rte_mbuf_check (const struct <b>rte_mbuf</b> * m, int is_header, const char ** reason)</h3>
<p>Sanity checks on a mbuf.</p>

<p>Almost like <b>rte_mbuf_sanity_check()</b>, but this function gives the reason if corruption is detected rather than panic.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The mbuf to be checked.
<br/>
<i>is_header</i> True if the mbuf is a packet header, false if it is a sub-segment of a packet (in this case, some fields like nb_segs are not checked)
<br/>
<i>reason</i> A reference to a string pointer where to store the reason why a mbuf is considered invalid.</p>
<p><b>Returns</b></p> <ul> <li>0 if no issue has been found, reason is left untouched.</li> <li>-1 if a problem is detected, reason then points to a string describing the reason why the mbuf is deemed invalid.</li>
</ul> <h3>struct <b>rte_mbuf</b> * rte_mbuf_raw_alloc (struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Allocate an uninitialized mbuf from mempool <i>mp</i>.</p>

<p>This function can be used by PMDs (especially in RX functions) to allocate an uninitialized mbuf. The driver is responsible of initializing all the required fields. See <b>rte_pktmbuf_reset()</b>. For standard needs, prefer <b>rte_pktmbuf_alloc()</b>.</p>

<p>The caller can expect that the following fields of the mbuf structure are initialized: buf_addr, buf_iova, buf_len, refcnt=1, nb_segs=1, next=NULL, pool, priv_size. The other fields must be initialized by the caller.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> The mempool from which mbuf is allocated.</p>
<p><b>Returns</b></p> <ul> <li>The pointer to the new mbuf on success.</li> <li>NULL if allocation failed.</li>
</ul> <p>Definition at line <b>622</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_mbuf_raw_alloc_bulk (struct <b>rte_mempool</b> * mp, struct <b>rte_mbuf</b> ** mbufs, unsigned int count) [static]</h3>
<p>Allocate a bulk of uninitialized mbufs from mempool <i>mp</i>.</p>

<p>This function can be used by PMDs (especially in Rx functions) to allocate a bulk of uninitialized mbufs. The driver is responsible of initializing all the required fields. See <b>rte_pktmbuf_reset()</b>. For standard needs, prefer <b>rte_pktmbuf_alloc_bulk()</b>.</p>

<p>The caller can expect that the following fields of the mbuf structure are initialized: buf_addr, buf_iova, buf_len, refcnt=1, nb_segs=1, next=NULL, pool, priv_size. The other fields must be initialized by the caller.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> The mempool from which mbufs are allocated.
<br/>
<i>mbufs</i> Array of pointers to mbufs.
<br/>
<i>count</i> Array size.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-ENOENT: Not enough entries in the mempool; no mbufs are retrieved.</li>
</ul> <p>Definition at line <b>663</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_mbuf_raw_free (struct <b>rte_mbuf</b> * m) [static]</h3>
<p>Put mbuf back into its original mempool.</p>

<p>The caller must ensure that the mbuf is direct and properly reinitialized (refcnt=1, next=NULL, nb_segs=1), as done by <b>rte_pktmbuf_prefree_seg()</b>.</p>

<p>This function should be used with care, when optimization is required. For standard needs, prefer <b>rte_pktmbuf_free()</b> or <b>rte_pktmbuf_free_seg()</b>.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The mbuf to be freed.</p>
<p>Definition at line <b>691</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_mbuf_raw_free_bulk (struct <b>rte_mempool</b> * mp, struct <b>rte_mbuf</b> ** mbufs, unsigned int count) [static]</h3>
<p>Put a bulk of mbufs allocated from the same mempool back into the mempool.</p>

<p>The caller must ensure that the mbufs come from the specified mempool, are direct and properly reinitialized (refcnt=1, next=NULL, nb_segs=1), as done by <b>rte_pktmbuf_prefree_seg()</b>.</p>

<p>This function should be used with care, when optimization is required. For standard needs, prefer <b>rte_pktmbuf_free_bulk()</b>.</p>

<p><b>See also</b></p>
<p><b>RTE_ETH_TX_OFFLOAD_MBUF_FAST_FREE</b></p>
<p><b>Parameters</b></p>
<p><i>mp</i> The mempool to which the mbufs belong.
<br/>
<i>mbufs</i> Array of pointers to packet mbufs. The array must not contain NULL pointers.
<br/>
<i>count</i> Array size.</p>
<p>Definition at line <b>719</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_init (struct <b>rte_mempool</b> * mp, void * opaque_arg, void * m, unsigned i)</h3>
<p>The packet mbuf constructor.</p>

<p>This function initializes some fields in the mbuf structure that are not modified by the user once created (origin pool, buffer start address, and so on). This function is given as a callback function to <b>rte_mempool_obj_iter()</b> or <b>rte_mempool_create()</b> at pool creation time.</p>

<p>This function expects that the mempool private area was previously initialized with <b>rte_pktmbuf_pool_init()</b>.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> The mempool from which mbufs originate.
<br/>
<i>opaque_arg</i> A pointer that can be used by the user to retrieve useful information for mbuf initialization. This pointer is the opaque argument passed to <b>rte_mempool_obj_iter()</b> or <b>rte_mempool_create()</b>.
<br/>
<i>m</i> The mbuf to initialize.
<br/>
<i>i</i> The index of the mbuf in the pool table.</p> <h3>void rte_pktmbuf_pool_init (struct <b>rte_mempool</b> * mp, void * opaque_arg)</h3>
<p>A packet mbuf pool constructor.</p>

<p>This function initializes the mempool private data in the case of a pktmbuf pool. This private data is needed by the driver. The function must be called on the mempool before it is used, or it can be given as a callback function to <b>rte_mempool_create()</b> at pool creation. It can be extended by the user, for example, to provide another packet size.</p>

<p>The mempool private area size must be at least equal to sizeof(struct rte_pktmbuf_pool_private).</p>

<p><b>Parameters</b></p>
<p><i>mp</i> The mempool from which mbufs originate.
<br/>
<i>opaque_arg</i> A pointer that can be used by the user to retrieve useful information for mbuf initialization. This pointer is the opaque argument passed to <b>rte_mempool_create()</b>.</p> <h3>struct <b>rte_mempool</b> * rte_pktmbuf_pool_create (const char * name, unsigned n, unsigned cache_size, uint16_t priv_size, uint16_t data_room_size, int socket_id)</h3>
<p>Create a mbuf pool.</p>

<p>This function creates and initializes a packet mbuf pool. It is a wrapper to <b>rte_mempool</b> functions.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the mbuf pool.
<br/>
<i>n</i> The number of elements in the mbuf pool. The optimum size (in terms of memory usage) for a mempool is when n is a power of two minus one: n = (2^q - 1).
<br/>
<i>cache_size</i> Size of the per-core object cache. See <b>rte_mempool_create()</b> for details.
<br/>
<i>priv_size</i> Size of application private are between the <b>rte_mbuf</b> structure and the data buffer. This value must be aligned to RTE_MBUF_PRIV_ALIGN.
<br/>
<i>data_room_size</i> Size of data buffer in each mbuf, including RTE_PKTMBUF_HEADROOM.
<br/>
<i>socket_id</i> The socket identifier where the memory should be allocated. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.</p>
<p><b>Returns</b></p>
<p>The pointer to the new allocated mempool, on success. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>EINVAL - cache size provided is too large, or priv_size is not aligned.</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>struct <b>rte_mempool</b> * rte_pktmbuf_pool_create_by_ops (const char * name, unsigned int n, unsigned int cache_size, uint16_t priv_size, uint16_t data_room_size, int socket_id, const char * ops_name)</h3>
<p>Create a mbuf pool with a given mempool ops name</p>

<p>This function creates and initializes a packet mbuf pool. It is a wrapper to <b>rte_mempool</b> functions.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the mbuf pool.
<br/>
<i>n</i> The number of elements in the mbuf pool. The optimum size (in terms of memory usage) for a mempool is when n is a power of two minus one: n = (2^q - 1).
<br/>
<i>cache_size</i> Size of the per-core object cache. See <b>rte_mempool_create()</b> for details.
<br/>
<i>priv_size</i> Size of application private are between the <b>rte_mbuf</b> structure and the data buffer. This value must be aligned to RTE_MBUF_PRIV_ALIGN.
<br/>
<i>data_room_size</i> Size of data buffer in each mbuf, including RTE_PKTMBUF_HEADROOM.
<br/>
<i>socket_id</i> The socket identifier where the memory should be allocated. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.
<br/>
<i>ops_name</i> The mempool ops name to be used for this mempool instead of default mempool. The value can be <i>NULL</i> to use default mempool.</p>
<p><b>Returns</b></p>
<p>The pointer to the new allocated mempool, on success. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>EINVAL - cache size provided is too large, or priv_size is not aligned.</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>struct <b>rte_mempool</b> * rte_pktmbuf_pool_create_extbuf (const char * name, unsigned int n, unsigned int cache_size, uint16_t priv_size, uint16_t data_room_size, int socket_id, const struct <b>rte_pktmbuf_extmem</b> * ext_mem, unsigned int ext_num)</h3>
<p>Create a mbuf pool with external pinned data buffers.</p>

<p>This function creates and initializes a packet mbuf pool that contains only mbufs with external buffer. It is a wrapper to <b>rte_mempool</b> functions.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the mbuf pool.
<br/>
<i>n</i> The number of elements in the mbuf pool. The optimum size (in terms of memory usage) for a mempool is when n is a power of two minus one: n = (2^q - 1).
<br/>
<i>cache_size</i> Size of the per-core object cache. See <b>rte_mempool_create()</b> for details.
<br/>
<i>priv_size</i> Size of application private are between the <b>rte_mbuf</b> structure and the data buffer. This value must be aligned to RTE_MBUF_PRIV_ALIGN.
<br/>
<i>data_room_size</i> Size of data buffer in each mbuf, including RTE_PKTMBUF_HEADROOM.
<br/>
<i>socket_id</i> The socket identifier where the memory should be allocated. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.
<br/>
<i>ext_mem</i> Pointer to the array of structures describing the external memory for data buffers. It is caller responsibility to register this memory with <b>rte_extmem_register()</b> (if needed), map this memory to appropriate physical device, etc.
<br/>
<i>ext_num</i> Number of elements in the ext_mem array.</p>
<p><b>Returns</b></p>
<p>The pointer to the new allocated mempool, on success. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>EINVAL - cache size provided is too large, or priv_size is not aligned.</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>uint16_t rte_pktmbuf_data_room_size (struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Get the data room size of mbufs stored in a pktmbuf_pool</p>

<p>The data room size is the amount of data that can be stored in a mbuf including the headroom (RTE_PKTMBUF_HEADROOM).</p>

<p><b>Parameters</b></p>
<p><i>mp</i> The packet mbuf pool.</p>
<p><b>Returns</b></p>
<p>The data room size of mbufs stored in this mempool.</p>
<p>Definition at line <b>920</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_reset_headroom (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Reset the data_off field of a packet mbuf to its default value.</p>

<p>The given mbuf must have only one segment, which should be empty.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf's data_off field has to be reset.</p>
<p>Definition at line <b>957</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_raw_reset_bulk (struct <b>rte_mempool</b> * mp, struct <b>rte_mbuf</b> ** mbufs, unsigned int count) [inline], [static]</h3>
<p>Reset the fields of a bulk of packet mbufs to their default values.</p>

<p>The caller must ensure that the mbufs come from the specified mempool, are direct and properly reinitialized (refcnt=1, next=NULL, nb_segs=1), as done by <b>rte_pktmbuf_prefree_seg()</b>.</p>

<p>This function should be used with care, when optimization is required. For standard needs, prefer <b>rte_pktmbuf_reset()</b>.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> The mempool to which the mbuf belongs.
<br/>
<i>mbufs</i> Array of pointers to packet mbufs. The array must not contain NULL pointers.
<br/>
<i>count</i> Array size.</p>
<p>Definition at line <b>982</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_reset (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Reset the fields of a packet mbuf to their default values.</p>

<p>The given mbuf must have only one segment.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf to be reset.</p>
<p>Definition at line <b>1015</b> of file <b>rte_mbuf.h</b>.</p> <h3>struct <b>rte_mbuf</b> * rte_pktmbuf_alloc (struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Allocate a new mbuf from a mempool.</p>

<p>This new mbuf contains one segment, which has a length of 0. The pointer to data is initialized to have some bytes of headroom in the buffer (if buffer size allows).</p>

<p><b>Parameters</b></p>
<p><i>mp</i> The mempool from which the mbuf is allocated.</p>
<p><b>Returns</b></p> <ul> <li>The pointer to the new mbuf on success.</li> <li>NULL if allocation failed.</li>
</ul> <p>Definition at line <b>1046</b> of file <b>rte_mbuf.h</b>.</p> <h3>int rte_pktmbuf_alloc_bulk (struct <b>rte_mempool</b> * pool, struct <b>rte_mbuf</b> ** mbufs, unsigned count) [inline], [static]</h3>
<p>Allocate a bulk of mbufs, initialize refcnt and reset the fields to default values.</p>

<p><b>Parameters</b></p>
<p><i>pool</i> The mempool from which mbufs are allocated.
<br/>
<i>mbufs</i> Array of pointers to mbufs
<br/>
<i>count</i> Array size</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENOENT: Not enough entries in the mempool; no mbufs are retrieved.</li>
</ul> <p>Definition at line <b>1068</b> of file <b>rte_mbuf.h</b>.</p> <h3>struct <b>rte_mbuf_ext_shared_info</b> * rte_pktmbuf_ext_shinfo_init_helper (void * buf_addr, uint16_t * buf_len, <b>rte_mbuf_extbuf_free_callback_t</b> free_cb, void * fcb_opaque) [inline], [static]</h3>
<p>Initialize shared data at the end of an external buffer before attaching to a mbuf by <b>rte_pktmbuf_attach_extbuf()</b><b>. This is not a mandatory initialization but a helper function to simply spare a few bytes at the end of the buffer for shared data. If shared data is allocated separately, this should not be called but application has to properly initialize the shared data according to its need.</b></p>

<p>Free callback and its argument is saved and the refcnt is set to 1.</p>

<p><b>Warning</b></p>
<p>The value of buf_len will be reduced to <b>RTE_PTR_DIFF(shinfo, buf_addr)</b> after this initialization. This shall be used for <b>rte_pktmbuf_attach_extbuf()</b><b></b></p>
<p><b>Parameters</b></p>
<p><i>buf_addr</i> The pointer to the external buffer.
<br/>
<i>buf_len</i> The pointer to length of the external buffer. Input value must be larger than the size of struct <b>rte_mbuf_ext_shared_info</b><b> and padding for alignment. If not enough, this function will return NULL. Adjusted buffer length will be returned through this pointer.</b>
<br/>
<i>free_cb</i> Free callback function to call when the external buffer needs to be freed.
<br/>
<i>fcb_opaque</i> Argument for the free callback function.</p>
<p><b>Returns</b></p>
<p>A pointer to the initialized shared data on success, return NULL otherwise.</p>
<p>Definition at line <b>1115</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_attach_extbuf (struct <b>rte_mbuf</b> * m, void * buf_addr, <b>rte_iova_t</b> buf_iova, uint16_t buf_len, struct <b>rte_mbuf_ext_shared_info</b> * shinfo) [inline], [static]</h3>
<p>Attach an external buffer to a mbuf.</p>

<p>User-managed anonymous buffer can be attached to an mbuf. When attaching it, corresponding free callback function and its argument should be provided via shinfo. This callback function will be called once all the mbufs are detached from the buffer (refcnt becomes zero).</p>

<p>The headroom length of the attaching mbuf will be set to zero and this can be properly adjusted after attachment. For example, <b>rte_pktmbuf_adj()</b><b> or </b><b>rte_pktmbuf_reset_headroom()</b><b> might be used.</b></p>

<p>Similarly, the packet length is initialized to 0. If the buffer contains data, the user has to adjust data_len and the pkt_len field of the mbuf accordingly.</p>

<p>More mbufs can be attached to the same external buffer by <b>rte_pktmbuf_attach()</b><b> once the external buffer has been attached by this API.</b></p>

<p>Detachment can be done by either <b>rte_pktmbuf_detach_extbuf()</b><b> or </b><b>rte_pktmbuf_detach()</b><b>.</b></p>

<p>Memory for shared data must be provided and user must initialize all of the content properly, especially free callback and refcnt. The pointer of shared data will be stored in m-&gt;shinfo. <b>rte_pktmbuf_ext_shinfo_init_helper</b><b> can help to simply spare a few bytes at the end of buffer for the shared data, store free callback and its argument and set the refcnt to 1. The following is an example:</b></p>

<p>struct <b>rte_mbuf_ext_shared_info</b> *shinfo = rte_pktmbuf_ext_shinfo_init_helper(buf_addr, &amp;buf_len, <br/> free_cb, fcb_arg); rte_pktmbuf_attach_extbuf(m, buf_addr, buf_iova, buf_len, shinfo); rte_pktmbuf_reset_headroom(m); rte_pktmbuf_adj(m, data_len);</p>

<p>Attaching an external buffer is quite similar to mbuf indirection in replacing buffer addresses and length of a mbuf, but a few differences:</p>
<ul> <li>When an indirect mbuf is attached, refcnt of the direct mbuf would be 2 as long as the direct mbuf itself isn't freed after the attachment. In such cases, the buffer area of a direct mbuf must be read-only. But external buffer has its own refcnt and it starts from 1. Unless multiple mbufs are attached to a mbuf having an external buffer, the external buffer is writable.</li> <li>There's no need to allocate buffer from a mempool. Any buffer can be attached with appropriate free callback and its IO address.</li> <li>Smaller metadata is required to maintain shared data such as refcnt.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.
<br/>
<i>buf_addr</i> The pointer to the external buffer.
<br/>
<i>buf_iova</i> IO address of the external buffer.
<br/>
<i>buf_len</i> The size of the external buffer.
<br/>
<i>shinfo</i> User-provided memory for shared data of the external buffer.</p>
<p>Definition at line <b>1197</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_dynfield_copy (struct <b>rte_mbuf</b> * mdst, const struct <b>rte_mbuf</b> * msrc) [inline], [static]</h3>
<p>Copy dynamic fields from msrc to mdst.</p>

<p><b>Parameters</b></p>
<p><i>mdst</i> The destination mbuf.
<br/>
<i>msrc</i> The source mbuf.</p>
<p>Definition at line <b>1234</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_attach (struct <b>rte_mbuf</b> * mi, struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Attach packet mbuf to another packet mbuf.</p>

<p>If the mbuf we are attaching to isn't a direct buffer and is attached to an external buffer, the mbuf being attached will be attached to the external buffer instead of mbuf indirection.</p>

<p>Otherwise, the mbuf will be indirectly attached. After attachment we refer the mbuf we attached as 'indirect', while mbuf we attached to as 'direct'. The direct mbuf's reference counter is incremented.</p>

<p>Right now, not supported:</p>
<ul> <li>attachment for already indirect mbuf (e.g. - mi has to be direct).</li> <li>mbuf we trying to attach (mi) is used by someone else e.g. it's reference counter is greater then 1.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>mi</i> The indirect packet mbuf.
<br/>
<i>m</i> The packet mbuf we're attaching to.</p>
<p>Definition at line <b>1276</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_detach (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Detach a packet mbuf from external buffer or direct buffer.</p>

<ul> <li>decrement refcnt and free the external/direct buffer if refcnt becomes zero.</li> <li>restore original mbuf address and length values.</li> <li>reset pktmbuf data and data_len to their default values.</li>
</ul>
<p>All other fields of the given packet mbuf will be left intact.</p>

<p>If the packet mbuf was allocated from the pool with pinned external buffers the rte_pktmbuf_detach does nothing with the mbuf of this kind, because the pinned buffers are not supposed to be detached.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The indirect attached packet mbuf.</p>
<p>Definition at line <b>1366</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>__rte_always_inline</b> struct <b>rte_mbuf</b> * rte_pktmbuf_prefree_seg (struct <b>rte_mbuf</b> * m) [static]</h3>
<p>Decrease reference counter and unlink a mbuf segment</p>

<p>This function does the same than a free, except that it does not return the segment to its pool. It decreases the reference counter, and if it reaches 0, it is detached from its parent for an indirect mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The mbuf to be unlinked</p>
<p><b>Returns</b></p> <ul> <li>(m) if it is the last reference. It can be recycled or freed.</li> <li>(NULL) if the mbuf still has remaining references on it.</li>
</ul> <p>Definition at line <b>1458</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_pktmbuf_free_seg (struct <b>rte_mbuf</b> * m) [static]</h3>
<p>Free a segment of a packet mbuf into its original mempool.</p>

<p>Free an mbuf, without parsing other segments in case of chained buffers.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf segment to be freed.</p>
<p>Definition at line <b>1496</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_free (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Free a packet mbuf back into its original mempool.</p>

<p>Free an mbuf, and all its segments in case of chained buffers. Each segment is added back into its original mempool.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf to be freed. If NULL, the function does nothing.</p>
<p>Definition at line <b>1512</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_free_bulk (struct <b>rte_mbuf</b> ** mbufs, unsigned int count)</h3>
<p>Free a bulk of packet mbufs back into their original mempools.</p>

<p>Free a bulk of mbufs, and all their segments in case of chained buffers. Each segment is added back into its original mempool.</p>

<p><b>Parameters</b></p>
<p><i>mbufs</i> Array of pointers to packet mbufs. The array may contain NULL pointers.
<br/>
<i>count</i> Array size.</p> <h3>struct <b>rte_mbuf</b> * rte_pktmbuf_clone (struct <b>rte_mbuf</b> * md, struct <b>rte_mempool</b> * mp)</h3>
<p>Create a &quot;clone&quot; of the given packet mbuf.</p>

<p>Walks through all segments of the given packet mbuf, and for each of them:</p>
<ul> <li>Creates a new packet mbuf from the given pool.</li> <li>Attaches newly created mbuf to the segment. Then updates pkt_len and nb_segs of the &quot;clone&quot; packet mbuf to match values from the original packet mbuf.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>md</i> The packet mbuf to be cloned.
<br/>
<i>mp</i> The mempool from which the &quot;clone&quot; mbufs are allocated.</p>
<p><b>Returns</b></p> <ul> <li>The pointer to the new &quot;clone&quot; mbuf on success.</li> <li>NULL if allocation fails.</li>
</ul> <h3>struct <b>rte_mbuf</b> * rte_pktmbuf_copy (const struct <b>rte_mbuf</b> * m, struct <b>rte_mempool</b> * mp, uint32_t offset, uint32_t length)</h3>
<p>Create a full copy of a given packet mbuf.</p>

<p>Copies all the data from a given packet mbuf to a newly allocated set of mbufs. The private data are is not copied.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf to be copied.
<br/>
<i>mp</i> The mempool from which the &quot;clone&quot; mbufs are allocated.
<br/>
<i>offset</i> The number of bytes to skip before copying. If the mbuf does not have that many bytes, it is an error and NULL is returned.
<br/>
<i>length</i> The upper limit on bytes to copy. Passing UINT32_MAX means all data (after offset).</p>
<p><b>Returns</b></p> <ul> <li>The pointer to the new &quot;clone&quot; mbuf on success.</li> <li>NULL if allocation fails.</li>
</ul> <h3>void rte_pktmbuf_refcnt_update (struct <b>rte_mbuf</b> * m, int16_t v) [inline], [static]</h3>
<p>Adds given value to the refcnt of all packet mbuf segments.</p>

<p>Walks through all segments of given packet mbuf and for each of them invokes <b>rte_mbuf_refcnt_update()</b>.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf whose refcnt to be updated.
<br/>
<i>v</i> The value to add to the mbuf's segments refcnt.</p>
<p>Definition at line <b>1596</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t rte_pktmbuf_headroom (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Get the headroom in a packet mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p><b>Returns</b></p>
<p>The length of the headroom.</p>
<p>Definition at line <b>1613</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint16_t rte_pktmbuf_tailroom (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Get the tailroom of a packet mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p><b>Returns</b></p>
<p>The length of the tailroom.</p>
<p>Definition at line <b>1627</b> of file <b>rte_mbuf.h</b>.</p> <h3>struct <b>rte_mbuf</b> * rte_pktmbuf_lastseg (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Get the last segment of the packet.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p><b>Returns</b></p>
<p>The last segment of the given mbuf.</p>
<p>Definition at line <b>1642</b> of file <b>rte_mbuf.h</b>.</p> <h3>char * rte_pktmbuf_prepend (struct <b>rte_mbuf</b> * m, uint16_t len) [inline], [static]</h3>
<p>Prepend len bytes to an mbuf data area.</p>

<p>Returns a pointer to the new data start address. If there is not enough headroom in the first segment, the function will return NULL, without modifying the mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pkt mbuf.
<br/>
<i>len</i> The amount of data to prepend (in bytes).</p>
<p><b>Returns</b></p>
<p>A pointer to the start of the newly prepended data, or NULL if there is not enough headroom space in the first segment</p>
<p>Definition at line <b>1685</b> of file <b>rte_mbuf.h</b>.</p> <h3>char * rte_pktmbuf_append (struct <b>rte_mbuf</b> * m, uint16_t len) [inline], [static]</h3>
<p>Append len bytes to an mbuf.</p>

<p>Append len bytes to an mbuf and return a pointer to the start address of the added data. If there is not enough tailroom in the last segment, the function will return NULL, without modifying the mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.
<br/>
<i>len</i> The amount of data to append (in bytes).</p>
<p><b>Returns</b></p>
<p>A pointer to the start of the newly appended data, or NULL if there is not enough tailroom space in the last segment</p>
<p>Definition at line <b>1718</b> of file <b>rte_mbuf.h</b>.</p> <h3>char * rte_pktmbuf_adj (struct <b>rte_mbuf</b> * m, uint16_t len) [inline], [static]</h3>
<p>Remove len bytes at the beginning of an mbuf.</p>

<p>Returns a pointer to the start address of the new data area. If the length is greater than the length of the first segment, then the function will fail and return NULL, without modifying the mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.
<br/>
<i>len</i> The amount of data to remove (in bytes).</p>
<p><b>Returns</b></p>
<p>A pointer to the new start of the data.</p>
<p>Definition at line <b>1749</b> of file <b>rte_mbuf.h</b>.</p> <h3>int rte_pktmbuf_trim (struct <b>rte_mbuf</b> * m, uint16_t len) [inline], [static]</h3>
<p>Remove len bytes of data at the end of the mbuf.</p>

<p>If the length is greater than the length of the last segment, the function will fail and return -1 without modifying the mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.
<br/>
<i>len</i> The amount of data to remove (in bytes).</p>
<p><b>Returns</b></p> <ul> <li>0: On success.</li> <li>-1: On error.</li>
</ul> <p>Definition at line <b>1779</b> of file <b>rte_mbuf.h</b>.</p> <h3>int rte_pktmbuf_is_contiguous (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Test if mbuf data is contiguous.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p><b>Returns</b></p> <ul> <li>1, if all data is contiguous (one segment).</li> <li>0, if there is several segments.</li>
</ul> <p>Definition at line <b>1803</b> of file <b>rte_mbuf.h</b>.</p> <h3>const void * rte_pktmbuf_read (const struct <b>rte_mbuf</b> * m, uint32_t off, uint32_t len, void * buf) [inline], [static]</h3>
<p>Read len data bytes in a mbuf at specified offset.</p>

<p>If the data is contiguous, return the pointer in the mbuf data, else copy the data in the buffer provided by the user and return its pointer.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.
<br/>
<i>off</i> The offset of the data in the mbuf.
<br/>
<i>len</i> The amount of bytes to read.
<br/>
<i>buf</i> The buffer where data is copied if it is not contiguous in mbuf data. Its length should be at least equal to the len parameter.</p>
<p><b>Returns</b></p>
<p>The pointer to the data, either in the mbuf if it is contiguous, or in the user buffer. If mbuf is too small, NULL is returned.</p>
<p>Definition at line <b>1835</b> of file <b>rte_mbuf.h</b>.</p> <h3>int rte_pktmbuf_chain (struct <b>rte_mbuf</b> * head, struct <b>rte_mbuf</b> * tail) [inline], [static]</h3>
<p>Chain an mbuf to another, thereby creating a segmented packet.</p>

<p>Note: The implementation will do a linear walk over the segments to find the tail entry. For cases when there are many segments, it's better to chain the entries manually.</p>

<p><b>Parameters</b></p>
<p><i>head</i> The head of the mbuf chain (the first packet)
<br/>
<i>tail</i> The mbuf to put last in the chain</p>
<p><b>Returns</b></p> <ul> <li>0, on success.</li> <li>-EOVERFLOW, if the chain segment limit exceeded</li>
</ul> <p>Definition at line <b>1860</b> of file <b>rte_mbuf.h</b>.</p> <h3><b>__rte_always_inline</b> uint64_t rte_mbuf_tx_offload (uint64_t il2, uint64_t il3, uint64_t il4, uint64_t tso, uint64_t ol3, uint64_t ol2, uint64_t unused) [static]</h3>
<p>For given input values generate raw tx_offload value. Note that it is caller responsibility to make sure that input parameters don't exceed maximum bit-field values.</p>
<p><b>Parameters</b></p>
<p><i>il2</i> l2_len value.
<br/>
<i>il3</i> l3_len value.
<br/>
<i>il4</i> l4_len value.
<br/>
<i>tso</i> tso_segsz value.
<br/>
<i>ol3</i> outer_l3_len value.
<br/>
<i>ol2</i> outer_l2_len value.
<br/>
<i>unused</i> unused value.</p>
<p><b>Returns</b></p>
<p>raw tx_offload value.</p>
<p>Definition at line <b>1907</b> of file <b>rte_mbuf.h</b>.</p> <h3>int rte_validate_tx_offload (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Validate general requirements for Tx offload in mbuf.</p>

<p>This function checks correctness and completeness of Tx offload settings.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf to be validated.</p>
<p><b>Returns</b></p>
<p>0 if packet is valid</p>
<p>Definition at line <b>1930</b> of file <b>rte_mbuf.h</b>.</p> <h3>int rte_pktmbuf_linearize (struct <b>rte_mbuf</b> * mbuf) [inline], [static]</h3>
<p>Linearize data in mbuf.</p>

<p>This function moves the mbuf data in the first segment if there is enough tailroom. The subsequent segments are unchained and freed.</p>

<p><b>Parameters</b></p>
<p><i>mbuf</i> mbuf to linearize</p>
<p><b>Returns</b></p> <ul> <li>0, on success</li> <li>-1, on error</li>
</ul> <p>Definition at line <b>1980</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_pktmbuf_dump (FILE * f, const struct <b>rte_mbuf</b> * m, unsigned dump_len)</h3>
<p>Dump an mbuf structure to a file.</p>

<p>Dump all fields for the given packet mbuf and all its associated segments (in the case of a chained buffer).</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output
<br/>
<i>m</i> The packet mbuf.
<br/>
<i>dump_len</i> If dump_len != 0, also dump the &quot;dump_len&quot; first data bytes of the packet.</p> <h3>uint32_t rte_mbuf_sched_queue_get (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Get the value of mbuf sched queue_id field.</p>
<p>Definition at line <b>2007</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint8_t rte_mbuf_sched_traffic_class_get (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Get the value of mbuf sched traffic_class field.</p>
<p>Definition at line <b>2016</b> of file <b>rte_mbuf.h</b>.</p> <h3>uint8_t rte_mbuf_sched_color_get (const struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Get the value of mbuf sched color field.</p>
<p>Definition at line <b>2025</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_sched_get (const struct <b>rte_mbuf</b> * m, uint32_t * queue_id, uint8_t * traffic_class, uint8_t * color) [inline], [static]</h3>
<p>Get the values of mbuf sched queue_id, traffic_class and color.</p>

<p><b>Parameters</b></p>
<p><i>m</i> Mbuf to read
<br/>
<i>queue_id</i> Returns the queue id
<br/>
<i>traffic_class</i> Returns the traffic class id
<br/>
<i>color</i> Returns the colour id</p>
<p>Definition at line <b>2043</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_sched_queue_set (struct <b>rte_mbuf</b> * m, uint32_t queue_id) [inline], [static]</h3>
<p>Set the mbuf sched queue_id to the defined value.</p>
<p>Definition at line <b>2058</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_sched_traffic_class_set (struct <b>rte_mbuf</b> * m, uint8_t traffic_class) [inline], [static]</h3>
<p>Set the mbuf sched traffic_class id to the defined value.</p>
<p>Definition at line <b>2067</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_sched_color_set (struct <b>rte_mbuf</b> * m, uint8_t color) [inline], [static]</h3>
<p>Set the mbuf sched color id to the defined value.</p>
<p>Definition at line <b>2076</b> of file <b>rte_mbuf.h</b>.</p> <h3>void rte_mbuf_sched_set (struct <b>rte_mbuf</b> * m, uint32_t queue_id, uint8_t traffic_class, uint8_t color) [inline], [static]</h3>
<p>Set the mbuf sched queue_id, traffic_class and color.</p>

<p><b>Parameters</b></p>
<p><i>m</i> Mbuf to set
<br/>
<i>queue_id</i> Queue id value to be set
<br/>
<i>traffic_class</i> Traffic class id value to be set
<br/>
<i>color</i> Color id to be set</p>
<p>Definition at line <b>2094</b> of file <b>rte_mbuf.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
