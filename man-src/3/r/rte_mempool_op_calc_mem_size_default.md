---
title: "rte_mempool_op_calc_mem_size_default(3)"
name: "rte_mempool_op_calc_mem_size_default"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_op_calc_mem_size_default/"
description: "rte_mempool.h"
---

<p>rte_mempool.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdalign.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdint.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_spinlock.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_lcore.h&gt;
#include &lt;rte_log.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_ring.h&gt;
#include &lt;rte_memcpy.h&gt;
#include &lt;rte_common.h&gt;
#include 'rte_mempool_trace_fp.h'</code></pre><h3>Data Structures</h3><p>struct rte_mempool_cache struct rte_mempool_objsz struct rte_mempool_objhdr struct rte_mempool_memhdr struct rte_mempool_info struct rte_mempool struct rte_mempool_ops struct rte_mempool_ops_table struct rte_mempool_mem_range_info</p><h3>Macros</h3><pre><code>#define RTE_MEMPOOL_HEADER_COOKIE1 0xbadbadbadadd2e55ULL
#define RTE_MEMPOOL_HEADER_COOKIE2 0xf2eef2eedadd2e55ULL
#define RTE_MEMPOOL_TRAILER_COOKIE 0xadd2e55badbadbadULL
#define RTE_MEMPOOL_ALIGN RTE_CACHE_LINE_SIZE
#define RTE_MEMPOOL_F_NO_SPREAD 0x0001
#define MEMPOOL_F_NO_SPREAD RTE_MEMPOOL_F_NO_SPREAD
#define RTE_MEMPOOL_F_NO_CACHE_ALIGN 0x0002
#define MEMPOOL_F_NO_CACHE_ALIGN RTE_MEMPOOL_F_NO_CACHE_ALIGN
#define RTE_MEMPOOL_F_SP_PUT 0x0004
#define MEMPOOL_F_SP_PUT RTE_MEMPOOL_F_SP_PUT
#define RTE_MEMPOOL_F_SC_GET 0x0008
#define MEMPOOL_F_SC_GET RTE_MEMPOOL_F_SC_GET
#define RTE_MEMPOOL_F_POOL_CREATED 0x0010
#define RTE_MEMPOOL_F_NO_IOVA_CONTIG 0x0020
#define MEMPOOL_F_NO_IOVA_CONTIG RTE_MEMPOOL_F_NO_IOVA_CONTIG
#define RTE_MEMPOOL_F_NON_IO 0x0040
#define RTE_MEMPOOL_VALID_USER_FLAGS
#define RTE_MEMPOOL_OPS_NAMESIZE 32
#define RTE_MEMPOOL_POPULATE_F_ALIGN_OBJ 0x0001
#define RTE_MEMPOOL_MAX_OPS_IDX 16
#define RTE_MEMPOOL_REGISTER_OPS(ops)</code></pre><h3>Typedefs</h3><pre><code>typedef void rte_mempool_memchunk_free_cb_t(struct rte_mempool_memhdr *memhdr, void *opaque)
typedef int(* rte_mempool_alloc_t) (struct rte_mempool *mp)
typedef void(* rte_mempool_free_t) (struct rte_mempool *mp)
typedef int(* rte_mempool_enqueue_t) (struct rte_mempool *mp, void *const *obj_table, unsigned int n)
typedef int(* rte_mempool_dequeue_t) (struct rte_mempool *mp, void **obj_table, unsigned int n)
typedef int(* rte_mempool_dequeue_contig_blocks_t) (struct rte_mempool *mp, void **first_obj_table, unsigned int n)
typedef unsigned(* rte_mempool_get_count) (const struct rte_mempool *mp)
typedef ssize_t(* rte_mempool_calc_mem_size_t) (const struct rte_mempool *mp, uint32_t obj_num, uint32_t pg_shift, size_t *min_chunk_size, size_t *align)
typedef void rte_mempool_populate_obj_cb_t(struct rte_mempool *mp, void *opaque, void *vaddr, rte_iova_t iova)
typedef int(* rte_mempool_populate_t) (struct rte_mempool *mp, unsigned int max_objs, void *vaddr, rte_iova_t iova, size_t len, rte_mempool_populate_obj_cb_t *obj_cb, void *obj_cb_arg)
typedef int(* rte_mempool_get_info_t) (const struct rte_mempool *mp, struct rte_mempool_info *info)
typedef void rte_mempool_obj_cb_t(struct rte_mempool *mp, void *opaque, void *obj, unsigned obj_idx)
typedef void rte_mempool_mem_cb_t(struct rte_mempool *mp, void *opaque, struct rte_mempool_memhdr *memhdr, unsigned mem_idx)
typedef void rte_mempool_ctor_t(struct rte_mempool *, void *)</code></pre><h3>Enumerations</h3><p>enum rte_mempool_event { RTE_MEMPOOL_EVENT_READY = 0, RTE_MEMPOOL_EVENT_DESTROY = 1 }</p><h3>Functions</h3><pre><code>RTE_STAILQ_HEAD (rte_mempool_objhdr_list, rte_mempool_objhdr)
RTE_STAILQ_HEAD (rte_mempool_memhdr_list, rte_mempool_memhdr)
static struct rte_mempool * rte_mempool_from_obj (void *obj)
ssize_t rte_mempool_op_calc_mem_size_default (const struct rte_mempool *mp, uint32_t obj_num, uint32_t pg_shift, size_t *min_chunk_size, size_t *align)
int rte_mempool_op_populate_default (struct rte_mempool *mp, unsigned int max_objs, void *vaddr, rte_iova_t iova, size_t len, rte_mempool_populate_obj_cb_t *obj_cb, void *obj_cb_arg)
int rte_mempool_ops_get_info (const struct rte_mempool *mp, struct rte_mempool_info *info)
int rte_mempool_set_ops_byname (struct rte_mempool *mp, const char *name, void *pool_config)
int rte_mempool_register_ops (const struct rte_mempool_ops *ops)
void rte_mempool_free (struct rte_mempool *mp)
struct rte_mempool * rte_mempool_create (const char *name, unsigned n, unsigned elt_size, unsigned cache_size, unsigned private_data_size, rte_mempool_ctor_t *mp_init, void *mp_init_arg, rte_mempool_obj_cb_t *obj_init, void *obj_init_arg, int socket_id, unsigned int flags) __rte_malloc __rte_dealloc(rte_mempool_free
struct rte_mempool struct rte_mempool * rte_mempool_create_empty (const char *name, unsigned int n, unsigned int elt_size, unsigned int cache_size, unsigned int private_data_size, int socket_id, unsigned int flags) __rte_malloc __rte_dealloc(rte_mempool_free
struct rte_mempool struct rte_mempool int rte_mempool_populate_iova (struct rte_mempool *mp, char *vaddr, rte_iova_t iova, size_t len, rte_mempool_memchunk_free_cb_t *free_cb, void *opaque)
int rte_mempool_populate_virt (struct rte_mempool *mp, char *addr, size_t len, size_t pg_sz, rte_mempool_memchunk_free_cb_t *free_cb, void *opaque)
int rte_mempool_populate_default (struct rte_mempool *mp)
int rte_mempool_populate_anon (struct rte_mempool *mp)
uint32_t rte_mempool_obj_iter (struct rte_mempool *mp, rte_mempool_obj_cb_t *obj_cb, void *obj_cb_arg)
uint32_t rte_mempool_mem_iter (struct rte_mempool *mp, rte_mempool_mem_cb_t *mem_cb, void *mem_cb_arg)
void rte_mempool_dump (FILE *f, struct rte_mempool *mp)
struct rte_mempool_cache * rte_mempool_cache_create (uint32_t size, int socket_id)
void rte_mempool_cache_free (struct rte_mempool_cache *cache)
static __rte_always_inline struct rte_mempool_cache * rte_mempool_default_cache (struct rte_mempool *mp, unsigned lcore_id)
static __rte_always_inline void rte_mempool_cache_flush (struct rte_mempool_cache *cache, struct rte_mempool *mp)
static __rte_always_inline void rte_mempool_generic_put (struct rte_mempool *mp, void *const *obj_table, unsigned int n, struct rte_mempool_cache *cache)
static __rte_always_inline void rte_mempool_put_bulk (struct rte_mempool *mp, void *const *obj_table, unsigned int n)
static __rte_always_inline void rte_mempool_put (struct rte_mempool *mp, void *obj)
static __rte_always_inline int rte_mempool_generic_get (struct rte_mempool *mp, void **obj_table, unsigned int n, struct rte_mempool_cache *cache)
static __rte_always_inline int rte_mempool_get_bulk (struct rte_mempool *mp, void **obj_table, unsigned int n)
static __rte_always_inline int rte_mempool_get (struct rte_mempool *mp, void **obj_p)
static __rte_always_inline int rte_mempool_get_contig_blocks (struct rte_mempool *mp, void **first_obj_table, unsigned int n)
unsigned int rte_mempool_avail_count (const struct rte_mempool *mp)
unsigned int rte_mempool_in_use_count (const struct rte_mempool *mp)
static int rte_mempool_full (const struct rte_mempool *mp)
static int rte_mempool_empty (const struct rte_mempool *mp)
static rte_iova_t rte_mempool_virt2iova (const void *elt)
void rte_mempool_audit (struct rte_mempool *mp)
static void * rte_mempool_get_priv (struct rte_mempool *mp)
void rte_mempool_list_dump (FILE *f)
struct rte_mempool * rte_mempool_lookup (const char *name)
uint32_t rte_mempool_calc_obj_size (uint32_t elt_size, uint32_t flags, struct rte_mempool_objsz *sz)
void rte_mempool_walk (void(*func)(struct rte_mempool *, void *arg), void *arg)
__rte_experimental int rte_mempool_get_mem_range (const struct rte_mempool *mp, struct rte_mempool_mem_range_info *mem_range)
__rte_experimental size_t rte_mempool_get_obj_alignment (const struct rte_mempool *mp)</code></pre><h3>Variables</h3><p>struct rte_mempool_ops_table rte_mempool_ops_table</p><h2>Detailed Description</h2>
<p>RTE Mempool.</p>

<p>A memory pool is an allocator of fixed-size object. It is identified by its name, and uses a ring to store free objects. It provides some other optional services, like a per-core object cache, and an alignment helper to ensure that objects are padded to spread them equally on all RAM channels, ranks, and so on.</p>

<p>Objects owned by a mempool should never be added in another mempool. When an object is freed using <b>rte_mempool_put()</b> or equivalent, the object data is not modified; the user can save some meta-data in the object data and retrieve them when allocating a new object.</p>

<p>Note: the mempool implementation is not preemptible. An lcore must not be interrupted by another task that uses the same mempool (because it uses a ring which is not preemptible). Also, usual mempool functions like <b>rte_mempool_get()</b> or <b>rte_mempool_put()</b> are designed to be called from an EAL thread due to the internal per-lcore cache. Due to the lack of caching, <b>rte_mempool_get()</b> or <b>rte_mempool_put()</b> performance will suffer when called by unregistered non-EAL threads. Instead, unregistered non-EAL threads should call <b>rte_mempool_generic_get()</b> or <b>rte_mempool_generic_put()</b> with a user cache created with <b>rte_mempool_cache_create()</b>.</p>
<p>Definition in file <b>rte_mempool.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MEMPOOL_HEADER_COOKIE1 0xbadbadbadadd2e55ULL</h3>
<p>Header cookie.</p>
<p>Definition at line <b>59</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_HEADER_COOKIE2 0xf2eef2eedadd2e55ULL</h3>
<p>Header cookie.</p>
<p>Definition at line <b>60</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_TRAILER_COOKIE 0xadd2e55badbadbadULL</h3>
<p>Trailer cookie.</p>
<p>Definition at line <b>61</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_ALIGN RTE_CACHE_LINE_SIZE</h3>
<p>Alignment of elements inside mempool.</p>
<p>Definition at line <b>139</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_F_NO_SPREAD 0x0001</h3>
<p>Spreading among memory channels not required.</p>
<p>Definition at line <b>275</b> of file <b>rte_mempool.h</b>.</p> <h3>#define MEMPOOL_F_NO_SPREAD <b>RTE_MEMPOOL_F_NO_SPREAD</b></h3>
<p>Backward compatibility synonym for RTE_MEMPOOL_F_NO_SPREAD. To be deprecated.</p>
<p>Definition at line <b>280</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_F_NO_CACHE_ALIGN 0x0002</h3>
<p>Do not align objects on cache lines.</p>
<p>Definition at line <b>282</b> of file <b>rte_mempool.h</b>.</p> <h3>#define MEMPOOL_F_NO_CACHE_ALIGN <b>RTE_MEMPOOL_F_NO_CACHE_ALIGN</b></h3>
<p>Backward compatibility synonym for RTE_MEMPOOL_F_NO_CACHE_ALIGN. To be deprecated.</p>
<p>Definition at line <b>287</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_F_SP_PUT 0x0004</h3>
<p>Default put is &quot;single-producer&quot;.</p>
<p>Definition at line <b>289</b> of file <b>rte_mempool.h</b>.</p> <h3>#define MEMPOOL_F_SP_PUT <b>RTE_MEMPOOL_F_SP_PUT</b></h3>
<p>Backward compatibility synonym for RTE_MEMPOOL_F_SP_PUT. To be deprecated.</p>
<p>Definition at line <b>294</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_F_SC_GET 0x0008</h3>
<p>Default get is &quot;single-consumer&quot;.</p>
<p>Definition at line <b>296</b> of file <b>rte_mempool.h</b>.</p> <h3>#define MEMPOOL_F_SC_GET <b>RTE_MEMPOOL_F_SC_GET</b></h3>
<p>Backward compatibility synonym for RTE_MEMPOOL_F_SC_GET. To be deprecated.</p>
<p>Definition at line <b>301</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_F_POOL_CREATED 0x0010</h3>
<p>Internal: pool is created.</p>
<p>Definition at line <b>303</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_F_NO_IOVA_CONTIG 0x0020</h3>
<p>Don't need IOVA contiguous objects.</p>
<p>Definition at line <b>305</b> of file <b>rte_mempool.h</b>.</p> <h3>#define MEMPOOL_F_NO_IOVA_CONTIG <b>RTE_MEMPOOL_F_NO_IOVA_CONTIG</b></h3>
<p>Backward compatibility synonym for RTE_MEMPOOL_F_NO_IOVA_CONTIG. To be deprecated.</p>
<p>Definition at line <b>310</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_F_NON_IO 0x0040</h3>
<p>Internal: no object from the pool can be used for device IO (DMA).</p>
<p>Definition at line <b>312</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_VALID_USER_FLAGS</h3>
<p><b>Value:</b></p>
<pre>    (RTE_MEMPOOL_F_NO_SPREAD \
    | RTE_MEMPOOL_F_NO_CACHE_ALIGN \
    | RTE_MEMPOOL_F_SP_PUT \
    | RTE_MEMPOOL_F_SC_GET \
    | RTE_MEMPOOL_F_NO_IOVA_CONTIG \
    )</pre>

<p>This macro lists all the mempool flags an application may request.</p>
<p>Definition at line <b>317</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_OPS_NAMESIZE 32</h3>
<p>Max length of ops struct name.</p>
<p>Definition at line <b>458</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_POPULATE_F_ALIGN_OBJ 0x0001</h3>
<p>Align objects on addresses multiple of total_elt_sz.</p>
<p>Definition at line <b>634</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_MAX_OPS_IDX 16</h3>
<p>Max registered ops structs</p>
<p>Definition at line <b>719</b> of file <b>rte_mempool.h</b>.</p> <h3>#define RTE_MEMPOOL_REGISTER_OPS( ops)</h3>
<p><b>Value:</b></p>
<pre>    RTE_INIT(mp_hdlr_init_##ops)                \
    {                           \
        rte_mempool_register_ops(&amp;ops);         \
    }</pre>

<p>Macro to statically register the ops of a mempool handler. Note that the rte_mempool_register_ops fails silently here when more than RTE_MEMPOOL_MAX_OPS_IDX is registered.</p>
<p>Definition at line <b>988</b> of file <b>rte_mempool.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void rte_mempool_memchunk_free_cb_t(struct <b>rte_mempool_memhdr</b> *memhdr, void *opaque)</h3>
<p>Callback used to free a memory chunk</p>
<p>Definition at line <b>197</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> int(* rte_mempool_alloc_t) (struct <b>rte_mempool</b> *mp)</h3>
<p>Prototype for implementation specific data provisioning function.</p>

<p>The function should provide the implementation specific memory for use by the other mempool ops functions in a given mempool ops struct. E.g. the default ops provides an instance of the <b>rte_ring</b> for this purpose. it will most likely point to a different type of data structure, and will be transparent to the application programmer. This function should set mp-&gt;pool_data.</p>
<p>Definition at line <b>470</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> void(* rte_mempool_free_t) (struct <b>rte_mempool</b> *mp)</h3>
<p>Free the opaque private data pointed to by mp-&gt;pool_data pointer.</p>
<p>Definition at line <b>475</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> int(* rte_mempool_enqueue_t) (struct <b>rte_mempool</b> *mp, void *const *obj_table, unsigned int n)</h3>
<p>Enqueue 'n' objects into the external pool.</p>
<p><b>Returns</b></p> 
<ul> <li>0: Success</li> <li>&lt;0: Error</li>
</ul> <p>Definition at line <b>483</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> int(* rte_mempool_dequeue_t) (struct <b>rte_mempool</b> *mp, void **obj_table, unsigned int n)</h3>
<p>Dequeue 'n' objects from the external pool.</p>
<p><b>Returns</b></p> 
<ul> <li>0: Success</li> <li>&lt;0: Error</li>
</ul> <p>Definition at line <b>492</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> int(* rte_mempool_dequeue_contig_blocks_t) (struct <b>rte_mempool</b> *mp, void **first_obj_table, unsigned int n)</h3>
<p>Dequeue a number of contiguous object blocks from the external pool.</p>
<p>Definition at line <b>498</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> unsigned(* rte_mempool_get_count) (const struct <b>rte_mempool</b> *mp)</h3>
<p>Return the number of available objects in the external pool.</p>
<p>Definition at line <b>504</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> ssize_t(* rte_mempool_calc_mem_size_t) (const struct <b>rte_mempool</b> *mp, uint32_t obj_num, uint32_t pg_shift, size_t *min_chunk_size, size_t *align)</h3>
<p>Calculate memory size required to store given number of objects.</p>

<p>If mempool objects are not required to be IOVA-contiguous (the flag RTE_MEMPOOL_F_NO_IOVA_CONTIG is set), min_chunk_size defines virtually contiguous chunk size. Otherwise, if mempool objects must be IOVA-contiguous (the flag RTE_MEMPOOL_F_NO_IOVA_CONTIG is clear), min_chunk_size defines IOVA-contiguous chunk size.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> Pointer to the memory pool.
<br/>
<i>obj_num</i> Number of objects.
<br/>
<i>pg_shift</i> LOG2 of the physical pages size. If set to 0, ignore page boundaries.
<br/>
<i>min_chunk_size</i> Location for minimum size of the memory chunk which may be used to store memory pool objects.
<br/>
<i>align</i> Location for required memory chunk alignment.</p>
<p><b>Returns</b></p>
<p>Required memory size.</p>
<p>Definition at line <b>529</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> void rte_mempool_populate_obj_cb_t(struct <b>rte_mempool</b> *mp, void *opaque, void *vaddr, <b>rte_iova_t</b> iova)</h3>
<p>Function to be called for each populated object.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>opaque</i> An opaque pointer passed to iterator.
<br/>
<i>vaddr</i> Object virtual address.
<br/>
<i>iova</i> Input/output virtual address of the object or RTE_BAD_IOVA.</p>
<p>Definition at line <b>595</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> int(* rte_mempool_populate_t) (struct <b>rte_mempool</b> *mp, unsigned int max_objs, void *vaddr, <b>rte_iova_t</b> iova, size_t len, <b>rte_mempool_populate_obj_cb_t</b> *obj_cb, void *obj_cb_arg)</h3>
<p>Populate memory pool objects using provided memory chunk.</p>

<p>Populated objects should be enqueued to the pool, e.g. using rte_mempool_ops_enqueue_bulk().</p>

<p>If the given IO address is unknown (iova = RTE_BAD_IOVA), the chunk doesn't need to be physically contiguous (only virtually), and allocated objects may span two pages.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>max_objs</i> Maximum number of objects to be populated.
<br/>
<i>vaddr</i> The virtual address of memory that should be used to store objects.
<br/>
<i>iova</i> The IO address
<br/>
<i>len</i> The length of memory in bytes.
<br/>
<i>obj_cb</i> Callback function to be executed for each populated object.
<br/>
<i>obj_cb_arg</i> An opaque pointer passed to the callback function.</p>
<p><b>Returns</b></p>
<p>The number of objects added on success. On error, no objects are populated and a negative errno is returned.</p>
<p>Definition at line <b>626</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> int(* rte_mempool_get_info_t) (const struct <b>rte_mempool</b> *mp, struct <b>rte_mempool_info</b> *info)</h3>
<p>Get some additional information about a mempool.</p>
<p>Definition at line <b>687</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> void rte_mempool_obj_cb_t(struct <b>rte_mempool</b> *mp, void *opaque, void *obj, unsigned obj_idx)</h3>
<p>An object callback function for mempool.</p>

<p>Used by <b>rte_mempool_create()</b> and <b>rte_mempool_obj_iter()</b>.</p>
<p>Definition at line <b>999</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> void rte_mempool_mem_cb_t(struct <b>rte_mempool</b> *mp, void *opaque, struct <b>rte_mempool_memhdr</b> *memhdr, unsigned mem_idx)</h3>
<p>A memory callback function for mempool.</p>

<p>Used by <b>rte_mempool_mem_iter()</b>.</p>
<p>Definition at line <b>1008</b> of file <b>rte_mempool.h</b>.</p> <h3><b>typedef</b> void rte_mempool_ctor_t(struct <b>rte_mempool</b> *, void *)</h3>
<p>A mempool constructor callback function.</p>

<p>Arguments are the mempool and the opaque pointer given by the user in <b>rte_mempool_create()</b>.</p>
<p>Definition at line <b>1018</b> of file <b>rte_mempool.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_mempool_event</b></h3>
<p>Mempool event type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MEMPOOL_EVENT_READY </i></b></dt> 
<dd>Occurs after a mempool is fully populated.</dd> 
<dt><b><i>RTE_MEMPOOL_EVENT_DESTROY </i></b></dt> 
<dd>Occurs before the destruction of a mempool begins.</dd>
</dl>
<p>Definition at line <b>1991</b> of file <b>rte_mempool.h</b>.</p> <h2>Function Documentation</h2> <h3>RTE_STAILQ_HEAD (rte_mempool_objhdr_list , <b>rte_mempool_objhdr</b> )</h3>
<p>A list of object headers type</p> <h3>RTE_STAILQ_HEAD (rte_mempool_memhdr_list , <b>rte_mempool_memhdr</b> )</h3>
<p>A list of memory where objects are stored</p> <h3>struct <b>rte_mempool</b> * rte_mempool_from_obj (void * obj) [inline], [static]</h3>
<p>Return a pointer to the mempool owning this object.</p>

<p><b>Parameters</b></p>
<p><i>obj</i> An object that is owned by a pool. If this is not the case, the behavior is undefined.</p>
<p><b>Returns</b></p>
<p>A pointer to the mempool structure.</p>
<p>Definition at line <b>392</b> of file <b>rte_mempool.h</b>.</p> <h3>ssize_t rte_mempool_op_calc_mem_size_default (const struct <b>rte_mempool</b> * mp, uint32_t obj_num, uint32_t pg_shift, size_t * min_chunk_size, size_t * align)</h3>
<p>Default way to calculate memory size required to store given number of objects.</p>

<p>Equivalent to rte_mempool_op_calc_mem_size_helper(mp, obj_num, pg_shift, 0, min_chunk_size, align).</p> <h3>int rte_mempool_op_populate_default (struct <b>rte_mempool</b> * mp, unsigned int max_objs, void * vaddr, <b>rte_iova_t</b> iova, size_t len, <b>rte_mempool_populate_obj_cb_t</b> * obj_cb, void * obj_cb_arg)</h3>
<p>Default way to populate memory pool object using provided memory chunk.</p>

<p>Equivalent to rte_mempool_op_populate_helper(mp, 0, max_objs, vaddr, iova, len, obj_cb, obj_cb_arg).</p> <h3>int rte_mempool_ops_get_info (const struct <b>rte_mempool</b> * mp, struct <b>rte_mempool_info</b> * info)</h3>
<p>Wrapper for mempool_ops get_info callback.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> Pointer to the memory pool.
<br/>
<i>info</i> Pointer to the <b>rte_mempool_info</b> structure</p>
<p><b>Returns</b></p> <ul> <li>0: Success; The mempool driver supports retrieving supplementary mempool information</li> <li>-ENOTSUP - doesn't support get_info ops (valid case).</li>
</ul> <h3>int rte_mempool_set_ops_byname (struct <b>rte_mempool</b> * mp, const char * name, void * pool_config)</h3>
<p>Set the ops of a mempool.</p>

<p>This can only be done on a mempool that is not populated, i.e. just after a call to <b>rte_mempool_create_empty()</b>.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> Pointer to the memory pool.
<br/>
<i>name</i> Name of the ops structure to use for this mempool.
<br/>
<i>pool_config</i> Opaque data that can be passed by the application to the ops functions.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; the mempool is now using the requested ops functions.</li> <li>-EINVAL - Invalid ops struct name provided.</li> <li>-EEXIST - mempool already has an ops struct assigned.</li>
</ul> <h3>int rte_mempool_register_ops (const struct <b>rte_mempool_ops</b> * ops)</h3>
<p>Register mempool operations.</p>

<p><b>Parameters</b></p>
<p><i>ops</i> Pointer to an ops structure to register.</p>
<p><b>Returns</b></p> <ul> <li>&gt;=0: Success; return the index of the ops struct in the table.</li> <li>-EINVAL - some missing callbacks while registering ops struct.</li> <li>-ENOSPC - the maximum number of ops structs has been reached.</li>
</ul> <h3>void rte_mempool_free (struct <b>rte_mempool</b> * mp)</h3>
<p>Free a mempool</p>

<p>Unlink the mempool from global list, free the memory chunks, and all memory referenced by the mempool. The objects must not be used by other cores as they will be freed.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure. If NULL then, the function does nothing.</p> <h3>struct <b>rte_mempool</b> * rte_mempool_create (const char * name, unsigned n, unsigned elt_size, unsigned cache_size, unsigned private_data_size, <b>rte_mempool_ctor_t</b> * mp_init, void * mp_init_arg, <b>rte_mempool_obj_cb_t</b> * obj_init, void * obj_init_arg, int socket_id, unsigned int flags)</h3>
<p>Create a new mempool named <i>name</i> in memory.</p>

<p>This function uses <b>rte_memzone_reserve()</b><b> to allocate memory. The pool contains n elements of elt_size. Its size is set to n.</b></p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the mempool.
<br/>
<i>n</i> The number of elements in the mempool. The optimum size (in terms of memory usage) for a mempool is when n is a power of two minus one: n = (2^q - 1).
<br/>
<i>elt_size</i> The size of each element.
<br/>
<i>cache_size</i> If cache_size is non-zero, the <b>rte_mempool</b> library will try to limit the accesses to the common lockless pool, by maintaining a per-lcore object cache. This argument must be lower or equal to RTE_MEMPOOL_CACHE_MAX_SIZE and n / 1.5. It is advised to choose cache_size to have &quot;n modulo cache_size == 0&quot;: if this is not the case, some elements will always stay in the pool and will never be used. The access to the per-lcore table is of course faster than the multi-producer/consumer pool. The cache can be disabled if the cache_size argument is set to 0; it can be useful to avoid losing objects in cache.
<br/>
<i>private_data_size</i> The size of the private data appended after the mempool structure. This is useful for storing some private data after the mempool structure, as is done for rte_mbuf_pool for example.
<br/>
<i>mp_init</i> A function pointer that is called for initialization of the pool, before object initialization. The user can initialize the private data in this function if needed. This parameter can be NULL if not needed.
<br/>
<i>mp_init_arg</i> An opaque pointer to data that can be used in the mempool constructor function.
<br/>
<i>obj_init</i> A function pointer that is called for each object at initialization of the pool. The user can set some meta data in objects if needed. This parameter can be NULL if not needed. The obj_init() function takes the mempool pointer, the init_arg, the object pointer and the object number as parameters.
<br/>
<i>obj_init_arg</i> An opaque pointer to data that can be used as an argument for each call to the object constructor function.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in the case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.
<br/>
<i>flags</i> The <i>flags</i> arguments is an OR of following flags:</p><ul> <li>RTE_MEMPOOL_F_NO_SPREAD: By default, objects addresses are spread between channels in RAM: the pool allocator will add padding between objects depending on the hardware configuration. See Memory alignment constraints for details. If this flag is set, the allocator will just align them to a cache line.</li> <li>RTE_MEMPOOL_F_NO_CACHE_ALIGN: By default, the returned objects are cache-aligned. This flag removes this constraint, and no padding will be present between objects. This flag implies RTE_MEMPOOL_F_NO_SPREAD.</li> <li>RTE_MEMPOOL_F_SP_PUT: If this flag is set, the default behavior when using <b>rte_mempool_put()</b> or <b>rte_mempool_put_bulk()</b> is &quot;single-producer&quot;. Otherwise, it is &quot;multi-producers&quot;.</li> <li>RTE_MEMPOOL_F_SC_GET: If this flag is set, the default behavior when using <b>rte_mempool_get()</b> or <b>rte_mempool_get_bulk()</b> is &quot;single-consumer&quot;. Otherwise, it is &quot;multi-consumers&quot;.</li> <li>RTE_MEMPOOL_F_NO_IOVA_CONTIG: If set, allocated objects won't necessarily be contiguous in IO memory.</li>
</ul> <p><b>Returns</b></p>
<p>The pointer to the new allocated mempool, on success. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>EINVAL - cache size provided is too large or an unknown flag was passed</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>struct <b>rte_mempool</b> struct <b>rte_mempool</b> * rte_mempool_create_empty (const char * name, unsigned int n, unsigned int elt_size, unsigned int cache_size, unsigned int private_data_size, int socket_id, unsigned int flags)</h3>
<p>Create an empty mempool</p>

<p>The mempool is allocated and initialized, but it is not populated: no memory is allocated for the mempool elements. The user has to call rte_mempool_populate_*() to add memory chunks to the pool. Once populated, the user may also want to initialize each object with <b>rte_mempool_obj_iter()</b>.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the mempool.
<br/>
<i>n</i> The maximum number of elements that can be added in the mempool. The optimum size (in terms of memory usage) for a mempool is when n is a power of two minus one: n = (2^q - 1).
<br/>
<i>elt_size</i> The size of each element.
<br/>
<i>cache_size</i> Size of the cache. See <b>rte_mempool_create()</b> for details.
<br/>
<i>private_data_size</i> The size of the private data appended after the mempool structure. This is useful for storing some private data after the mempool structure, as is done for rte_mbuf_pool for example.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in the case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.
<br/>
<i>flags</i> Flags controlling the behavior of the mempool. See <b>rte_mempool_create()</b> for details.</p>
<p><b>Returns</b></p>
<p>The pointer to the new allocated mempool, on success. NULL on error with rte_errno set appropriately. See <b>rte_mempool_create()</b> for details.</p> <h3>struct <b>rte_mempool</b> struct <b>rte_mempool</b> int rte_mempool_populate_iova (struct <b>rte_mempool</b> * mp, char * vaddr, <b>rte_iova_t</b> iova, size_t len, <b>rte_mempool_memchunk_free_cb_t</b> * free_cb, void * opaque)</h3>
<p>Add physically contiguous memory for objects in the pool at init</p>

<p>Add a virtually and physically contiguous memory chunk in the pool where objects can be instantiated.</p>

<p>If the given IO address is unknown (iova = RTE_BAD_IOVA), the chunk doesn't need to be physically contiguous (only virtually), and allocated objects may span two pages.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>vaddr</i> The virtual address of memory that should be used to store objects.
<br/>
<i>iova</i> The IO address
<br/>
<i>len</i> The length of memory in bytes.
<br/>
<i>free_cb</i> The callback used to free this chunk when destroying the mempool.
<br/>
<i>opaque</i> An opaque argument passed to free_cb.</p>
<p><b>Returns</b></p>
<p>The number of objects added on success (strictly positive). On error, the chunk is not added in the memory list of the mempool the following code is returned: (0): not enough room in chunk for one object. (-ENOSPC): mempool is already populated. (-ENOMEM): allocation failure.</p> <h3>int rte_mempool_populate_virt (struct <b>rte_mempool</b> * mp, char * addr, size_t len, size_t pg_sz, <b>rte_mempool_memchunk_free_cb_t</b> * free_cb, void * opaque)</h3>
<p>Add virtually contiguous memory for objects in the pool at init</p>

<p>Add a virtually contiguous memory chunk in the pool where objects can be instantiated.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>addr</i> The virtual address of memory that should be used to store objects.
<br/>
<i>len</i> The length of memory in bytes.
<br/>
<i>pg_sz</i> The size of memory pages in this virtual area.
<br/>
<i>free_cb</i> The callback used to free this chunk when destroying the mempool.
<br/>
<i>opaque</i> An opaque argument passed to free_cb.</p>
<p><b>Returns</b></p>
<p>The number of objects added on success (strictly positive). On error, the chunk is not added in the memory list of the mempool the following code is returned: (0): not enough room in chunk for one object. (-ENOSPC): mempool is already populated. (-ENOMEM): allocation failure.</p> <h3>int rte_mempool_populate_default (struct <b>rte_mempool</b> * mp)</h3>
<p>Add memory for objects in the pool at init</p>

<p>This is the default function used by <b>rte_mempool_create()</b> to populate the mempool. It adds memory allocated using <b>rte_memzone_reserve()</b>.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p>
<p><b>Returns</b></p>
<p>The number of objects added on success. On error, the chunk is not added in the memory list of the mempool and a negative errno is returned.</p> <h3>int rte_mempool_populate_anon (struct <b>rte_mempool</b> * mp)</h3>
<p>Add memory from anonymous mapping for objects in the pool at init</p>

<p>This function mmap an anonymous memory zone that is locked in memory to store the objects of the mempool.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p>
<p><b>Returns</b></p>
<p>The number of objects added on success. On error, 0 is returned, rte_errno is set, and the chunk is not added in the memory list of the mempool.</p> <h3>uint32_t rte_mempool_obj_iter (struct <b>rte_mempool</b> * mp, <b>rte_mempool_obj_cb_t</b> * obj_cb, void * obj_cb_arg)</h3>
<p>Call a function for each mempool element</p>

<p>Iterate across all objects attached to a <b>rte_mempool</b> and call the callback function on it.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to an initialized mempool.
<br/>
<i>obj_cb</i> A function pointer that is called for each object.
<br/>
<i>obj_cb_arg</i> An opaque pointer passed to the callback function.</p>
<p><b>Returns</b></p>
<p>Number of objects iterated.</p> <h3>uint32_t rte_mempool_mem_iter (struct <b>rte_mempool</b> * mp, <b>rte_mempool_mem_cb_t</b> * mem_cb, void * mem_cb_arg)</h3>
<p>Call a function for each mempool memory chunk</p>

<p>Iterate across all memory chunks attached to a <b>rte_mempool</b> and call the callback function on it.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to an initialized mempool.
<br/>
<i>mem_cb</i> A function pointer that is called for each memory chunk.
<br/>
<i>mem_cb_arg</i> An opaque pointer passed to the callback function.</p>
<p><b>Returns</b></p>
<p>Number of memory chunks iterated.</p> <h3>void rte_mempool_dump (FILE * f, struct <b>rte_mempool</b> * mp)</h3>
<p>Dump the status of the mempool to a file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output
<br/>
<i>mp</i> A pointer to the mempool structure.</p> <h3>struct <b>rte_mempool_cache</b> * rte_mempool_cache_create (uint32_t size, int socket_id)</h3>
<p>Create a user-owned mempool cache.</p>

<p>This can be used by unregistered non-EAL threads to enable caching when they interact with a mempool.</p>

<p><b>Parameters</b></p>
<p><i>size</i> The size of the mempool cache. See <b>rte_mempool_create()</b>'s cache_size parameter description for more information. The same limits and considerations apply here too.
<br/>
<i>socket_id</i> The socket identifier in the case of NUMA. The value can be SOCKET_ID_ANY if there is no NUMA constraint for the reserved zone.</p> <h3>void rte_mempool_cache_free (struct <b>rte_mempool_cache</b> * cache)</h3>
<p>Free a user-owned mempool cache.</p>

<p><b>Parameters</b></p>
<p><i>cache</i> A pointer to the mempool cache.</p> <h3><b>__rte_always_inline</b> struct <b>rte_mempool_cache</b> * rte_mempool_default_cache (struct <b>rte_mempool</b> * mp, unsigned lcore_id) [static]</h3>
<p>Get a pointer to the per-lcore default mempool cache.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>lcore_id</i> The logical core id.</p>
<p><b>Returns</b></p>
<p>A pointer to the mempool cache or NULL if disabled or unregistered non-EAL thread.</p>
<p>Definition at line <b>1339</b> of file <b>rte_mempool.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_mempool_cache_flush (struct <b>rte_mempool_cache</b> * cache, struct <b>rte_mempool</b> * mp) [static]</h3>
<p>Flush a user-owned mempool cache to the specified mempool.</p>

<p><b>Parameters</b></p>
<p><i>cache</i> A pointer to the mempool cache.
<br/>
<i>mp</i> A pointer to the mempool.</p>
<p>Definition at line <b>1361</b> of file <b>rte_mempool.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_mempool_generic_put (struct <b>rte_mempool</b> * mp, void *const * obj_table, unsigned int n, struct <b>rte_mempool_cache</b> * cache) [static]</h3>
<p>Put several objects back in the mempool.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to add in the mempool from the obj_table.
<br/>
<i>cache</i> A pointer to a mempool cache structure. May be NULL if not needed.</p>
<p>Definition at line <b>1451</b> of file <b>rte_mempool.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_mempool_put_bulk (struct <b>rte_mempool</b> * mp, void *const * obj_table, unsigned int n) [static]</h3>
<p>Put several objects back in the mempool.</p>

<p>This function calls the multi-producer or the single-producer version depending on the default behavior that was specified at mempool creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to add in the mempool from obj_table.</p>
<p>Definition at line <b>1474</b> of file <b>rte_mempool.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_mempool_put (struct <b>rte_mempool</b> * mp, void * obj) [static]</h3>
<p>Put one object back in the mempool.</p>

<p>This function calls the multi-producer or the single-producer version depending on the default behavior that was specified at mempool creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>obj</i> A pointer to the object to be added.</p>
<p>Definition at line <b>1496</b> of file <b>rte_mempool.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_mempool_generic_get (struct <b>rte_mempool</b> * mp, void ** obj_table, unsigned int n, struct <b>rte_mempool_cache</b> * cache) [static]</h3>
<p>Get several objects from the mempool.</p>

<p>If cache is enabled, objects will be retrieved first from cache, subsequently from the common pool. Note that it can return -ENOENT when the local cache and common pool are empty, even if cache from other lcores are full.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to get from mempool to obj_table.
<br/>
<i>cache</i> A pointer to a mempool cache structure. May be NULL if not needed.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects taken.</li> <li>-ENOENT: Not enough entries in the mempool; no object is retrieved.</li>
</ul> <p>Definition at line <b>1657</b> of file <b>rte_mempool.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_mempool_get_bulk (struct <b>rte_mempool</b> * mp, void ** obj_table, unsigned int n) [static]</h3>
<p>Get several objects from the mempool.</p>

<p>This function calls the multi-consumers or the single-consumer version, depending on the default behaviour that was specified at mempool creation time (see flags).</p>

<p>If cache is enabled, objects will be retrieved first from cache, subsequently from the common pool. Note that it can return -ENOENT when the local cache and common pool are empty, even if cache from other lcores are full.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to get from the mempool to obj_table.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects taken</li> <li>-ENOENT: Not enough entries in the mempool; no object is retrieved.</li>
</ul> <p>Definition at line <b>1691</b> of file <b>rte_mempool.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_mempool_get (struct <b>rte_mempool</b> * mp, void ** obj_p) [static]</h3>
<p>Get one object from the mempool.</p>

<p>This function calls the multi-consumers or the single-consumer version, depending on the default behavior that was specified at mempool creation (see flags).</p>

<p>If cache is enabled, objects will be retrieved first from cache, subsequently from the common pool. Note that it can return -ENOENT when the local cache and common pool are empty, even if cache from other lcores are full.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>obj_p</i> A pointer to a void * pointer (object) that will be filled.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects taken.</li> <li>-ENOENT: Not enough entries in the mempool; no object is retrieved.</li>
</ul> <p>Definition at line <b>1720</b> of file <b>rte_mempool.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_mempool_get_contig_blocks (struct <b>rte_mempool</b> * mp, void ** first_obj_table, unsigned int n) [static]</h3>
<p>Get a contiguous blocks of objects from the mempool.</p>

<p>If cache is enabled, consider to flush it first, to reuse objects as soon as possible.</p>

<p>The application should check that the driver supports the operation by calling <b>rte_mempool_ops_get_info()</b> and checking that contig_block_size is not zero.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.
<br/>
<i>first_obj_table</i> A pointer to a pointer to the first object in each block.
<br/>
<i>n</i> The number of blocks to get from mempool.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; blocks taken.</li> <li>-ENOBUFS: Not enough entries in the mempool; no object is retrieved.</li> <li>-EOPNOTSUPP: The mempool driver does not support block dequeue</li>
</ul> <p>Definition at line <b>1747</b> of file <b>rte_mempool.h</b>.</p> <h3>unsigned int rte_mempool_avail_count (const struct <b>rte_mempool</b> * mp)</h3>
<p>Return the number of entries in the mempool.</p>

<p>When cache is enabled, this function has to browse the length of all lcores, so it should not be used in a data path, but only for debug purposes. User-owned mempool caches are not accounted for.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p>
<p><b>Returns</b></p>
<p>The number of entries in the mempool.</p> <h3>unsigned int rte_mempool_in_use_count (const struct <b>rte_mempool</b> * mp)</h3>
<p>Return the number of elements which have been allocated from the mempool</p>

<p>When cache is enabled, this function has to browse the length of all lcores, so it should not be used in a data path, but only for debug purposes.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p>
<p><b>Returns</b></p>
<p>The number of free entries in the mempool.</p> <h3>int rte_mempool_full (const struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Test if the mempool is full.</p>

<p>When cache is enabled, this function has to browse the length of all lcores, so it should not be used in a data path, but only for debug purposes. User-owned mempool caches are not accounted for.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p>
<p><b>Returns</b></p> <ul> <li>1: The mempool is full.</li> <li>0: The mempool is not full.</li>
</ul> <p>Definition at line <b>1810</b> of file <b>rte_mempool.h</b>.</p> <h3>int rte_mempool_empty (const struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Test if the mempool is empty.</p>

<p>When cache is enabled, this function has to browse the length of all lcores, so it should not be used in a data path, but only for debug purposes. User-owned mempool caches are not accounted for.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p>
<p><b>Returns</b></p> <ul> <li>1: The mempool is empty.</li> <li>0: The mempool is not empty.</li>
</ul> <p>Definition at line <b>1829</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_iova_t</b> rte_mempool_virt2iova (const void * elt) [inline], [static]</h3>
<p>Return the IO address of elt, which is an element of the pool mp.</p>

<p><b>Parameters</b></p>
<p><i>elt</i> A pointer (virtual address) to the element of the pool.</p>
<p><b>Returns</b></p>
<p>The IO address of the elt element. If the mempool was created with RTE_MEMPOOL_F_NO_IOVA_CONTIG, the returned value is RTE_BAD_IOVA.</p>
<p>Definition at line <b>1845</b> of file <b>rte_mempool.h</b>.</p> <h3>void rte_mempool_audit (struct <b>rte_mempool</b> * mp)</h3>
<p>Check the consistency of mempool objects.</p>

<p>Verify the coherency of fields in the mempool structure. Also check that the cookies of mempool objects (even the ones that are not present in pool) have a correct value. If not, a panic will occur.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p> <h3>void * rte_mempool_get_priv (struct <b>rte_mempool</b> * mp) [inline], [static]</h3>
<p>Return a pointer to the private data in an mempool structure.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> A pointer to the mempool structure.</p>
<p><b>Returns</b></p>
<p>A pointer to the private data.</p>
<p>Definition at line <b>1873</b> of file <b>rte_mempool.h</b>.</p> <h3>void rte_mempool_list_dump (FILE * f)</h3>
<p>Dump the status of all mempools on the console</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p> <h3>struct <b>rte_mempool</b> * rte_mempool_lookup (const char * name)</h3>
<p>Search a mempool from its name</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the mempool.</p>
<p><b>Returns</b></p>
<p>The pointer to the mempool matching the name, or NULL if not found. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3>uint32_t rte_mempool_calc_obj_size (uint32_t elt_size, uint32_t flags, struct <b>rte_mempool_objsz</b> * sz)</h3>
<p>Get the header, trailer and total size of a mempool element.</p>

<p>Given a desired size of the mempool element and mempool flags, calculates header, trailer, body and total sizes of the mempool object.</p>

<p><b>Parameters</b></p>
<p><i>elt_size</i> The size of each element, without header and trailer.
<br/>
<i>flags</i> The flags used for the mempool creation. Consult <b>rte_mempool_create()</b> for more information about possible values. The size of each element.
<br/>
<i>sz</i> The calculated detailed size the mempool object. May be NULL.</p>
<p><b>Returns</b></p>
<p>Total size of the mempool object.</p> <h3>void rte_mempool_walk (void(* func )(struct <b>rte_mempool</b> *, void *arg), void * arg)</h3>
<p>Walk list of all memory pools</p>

<p><b>Parameters</b></p>
<p><i>func</i> Iterator function
<br/>
<i>arg</i> Argument passed to iterator</p> <h3>__rte_experimental int rte_mempool_get_mem_range (const struct <b>rte_mempool</b> * mp, struct <b>rte_mempool_mem_range_info</b> * mem_range)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get information about the memory range used to store objects in the mempool.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> Pointer to an initialized mempool.
<br/>
<i>mem_range</i> Pointer to struct which is used to return lowest address, length of the memory range containing all the addresses, and whether these addresses are contiguous.</p>
<p><b>Returns</b></p>
<p>0 on success, -EINVAL if mempool is not valid or mem_range is NULL.</p> <h3>__rte_experimental size_t rte_mempool_get_obj_alignment (const struct <b>rte_mempool</b> * mp)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Return alignment of objects stored in the mempool.</p>

<p><b>Parameters</b></p>
<p><i>mp</i> Pointer to a mempool.</p>
<p><b>Returns</b></p>
<p>Object alignment if mp is valid. 0 if mp is NULL.</p> <h2>Variable Documentation</h2> <h3>struct rte_mempool_ops_table rte_mempool_ops_table [extern]</h3>
<p>Array of registered ops structs.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
