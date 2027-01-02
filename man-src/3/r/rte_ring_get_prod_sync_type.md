---
title: "rte_ring_get_prod_sync_type(3)"
name: "rte_ring_get_prod_sync_type"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring_get_prod_sync_type/"
description: "rte_ring.h"
---

<p>rte_ring.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_ring_core.h&gt;
#include &lt;rte_ring_elem.h&gt;</code></pre><h3>Functions</h3><pre><code>ssize_t rte_ring_get_memsize (unsigned int count)
int rte_ring_init (struct rte_ring *r, const char *name, unsigned int count, unsigned int flags)
void rte_ring_free (struct rte_ring *r)
struct rte_ring * rte_ring_create (const char *name, unsigned int count, int socket_id, unsigned int flags) __rte_malloc __rte_dealloc(rte_ring_free
struct rte_ring void rte_ring_dump (FILE *f, const struct rte_ring *r)
__rte_experimental void rte_ring_headtail_dump (FILE *f, const char *prefix, const struct rte_ring_headtail *r)
static __rte_always_inline unsigned int rte_ring_mp_enqueue_bulk (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_sp_enqueue_bulk (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_bulk (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline int rte_ring_mp_enqueue (struct rte_ring *r, void *obj)
static __rte_always_inline int rte_ring_sp_enqueue (struct rte_ring *r, void *obj)
static __rte_always_inline int rte_ring_enqueue (struct rte_ring *r, void *obj)
static __rte_always_inline unsigned int rte_ring_mc_dequeue_bulk (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_sc_dequeue_bulk (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_bulk (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline int rte_ring_mc_dequeue (struct rte_ring *r, void **obj_p)
static __rte_always_inline int rte_ring_sc_dequeue (struct rte_ring *r, void **obj_p)
static __rte_always_inline int rte_ring_dequeue (struct rte_ring *r, void **obj_p)
void rte_ring_reset (struct rte_ring *r)
static unsigned int rte_ring_count (const struct rte_ring *r)
static unsigned int rte_ring_free_count (const struct rte_ring *r)
static int rte_ring_full (const struct rte_ring *r)
static int rte_ring_empty (const struct rte_ring *r)
static unsigned int rte_ring_get_size (const struct rte_ring *r)
static unsigned int rte_ring_get_capacity (const struct rte_ring *r)
static enum rte_ring_sync_type rte_ring_get_prod_sync_type (const struct rte_ring *r)
static int rte_ring_is_prod_single (const struct rte_ring *r)
static enum rte_ring_sync_type rte_ring_get_cons_sync_type (const struct rte_ring *r)
static int rte_ring_is_cons_single (const struct rte_ring *r)
void rte_ring_list_dump (FILE *f)
struct rte_ring * rte_ring_lookup (const char *name)
static __rte_always_inline unsigned int rte_ring_mp_enqueue_burst (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_sp_enqueue_burst (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_burst (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_dequeue_burst (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_sc_dequeue_burst (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_burst (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)</code></pre><h2>Detailed Description</h2>
<p>RTE Ring</p>

<p>The Ring Manager is a fixed-size queue, implemented as a table of pointers. Head and tail pointers are modified atomically, allowing concurrent access to it. It has the following features:</p>

<ul> <li>FIFO (First In First Out)</li> <li>Maximum size is fixed; the pointers are stored in a table.</li> <li>Lockless implementation.</li> <li>Multi- or single-consumer dequeue.</li> <li>Multi- or single-producer enqueue.</li> <li>Bulk dequeue.</li> <li>Bulk enqueue.</li> <li>Ability to select different sync modes for producer/consumer.</li> <li>Dequeue start/finish (depending on consumer sync modes).</li> <li>Enqueue start/finish (depending on producer sync mode).</li>
</ul>
<p>Note: the ring implementation is not preemptible. Refer to Programmer's guide/Environment Abstraction Layer/Multiple pthread/Known Issues/rte_ring for more information.</p>
<p>Definition in file <b>rte_ring.h</b>.</p> <h2>Function Documentation</h2> <h3>ssize_t rte_ring_get_memsize (unsigned int count)</h3>
<p>Calculate the memory size needed for a ring</p>

<p>This function returns the number of bytes needed for a ring, given the number of elements in it. This value is the sum of the size of the structure <b>rte_ring</b> and the size of the memory needed by the objects pointers. The value is aligned to a cache line size.</p>

<p><b>Parameters</b></p>
<p><i>count</i> The number of elements in the ring (must be a power of 2).</p>
<p><b>Returns</b></p> <ul> <li>The memory size needed for the ring on success.</li> <li>-EINVAL if count is not a power of 2.</li>
</ul> <h3>int rte_ring_init (struct <b>rte_ring</b> * r, const char * name, unsigned int count, unsigned int flags)</h3>
<p>Initialize a ring structure.</p>

<p>Initialize a ring structure in memory pointed by &quot;r&quot;. The size of the memory area must be large enough to store the ring structure and the object table. It is advised to use <b>rte_ring_get_memsize()</b> to get the appropriate size.</p>

<p>The ring size is set to <i>count</i>, which must be a power of two. The real usable ring size is <i>count-1</i> instead of <i>count</i> to differentiate a full ring from an empty ring.</p>

<p>The ring is not added in RTE_TAILQ_RING global list. Indeed, the memory given by the caller may not be shareable among dpdk processes.</p>

<p><b>Parameters</b></p>
<p><i>r</i> The pointer to the ring structure followed by the objects table.
<br/>
<i>name</i> The name of the ring.
<br/>
<i>count</i> The number of elements in the ring (must be a power of 2, unless RING_F_EXACT_SZ is set in flags).
<br/>
<i>flags</i> An OR of the following:</p><dl> 
<dt>•</dt> 
<dd>One of mutually exclusive flags that define producer behavior:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>RING_F_SP_ENQ: If this flag is set, the default behavior when using <b>rte_ring_enqueue()</b><b> or </b><b>rte_ring_enqueue_bulk()</b><b> is &quot;single-producer&quot;.</b></dd> 
<dt> •</dt> 
<dd>RING_F_MP_RTS_ENQ: If this flag is set, the default behavior when using <b>rte_ring_enqueue()</b><b> or </b><b>rte_ring_enqueue_bulk()</b><b> is &quot;multi-producer RTS mode&quot;.</b></dd> 
<dt> •</dt> 
<dd>RING_F_MP_HTS_ENQ: If this flag is set, the default behavior when using <b>rte_ring_enqueue()</b><b> or </b><b>rte_ring_enqueue_bulk()</b><b> is &quot;multi-producer HTS mode&quot;. If none of these flags is set, then default &quot;multi-producer&quot; behavior is selected.</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>One of mutually exclusive flags that define consumer behavior:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>RING_F_SC_DEQ: If this flag is set, the default behavior when using <b>rte_ring_dequeue()</b><b> or </b><b>rte_ring_dequeue_bulk()</b><b> is &quot;single-consumer&quot;. Otherwise, it is &quot;multi-consumers&quot;.</b></dd> 
<dt> •</dt> 
<dd>RING_F_MC_RTS_DEQ: If this flag is set, the default behavior when using <b>rte_ring_dequeue()</b><b> or </b><b>rte_ring_dequeue_bulk()</b><b> is &quot;multi-consumer RTS mode&quot;.</b></dd> 
<dt> •</dt> 
<dd>RING_F_MC_HTS_DEQ: If this flag is set, the default behavior when using <b>rte_ring_dequeue()</b><b> or </b><b>rte_ring_dequeue_bulk()</b><b> is &quot;multi-consumer HTS mode&quot;. If none of these flags is set, then default &quot;multi-consumer&quot; behavior is selected.</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>RING_F_EXACT_SZ: If this flag is set, the ring will hold exactly the requested number of entries, and the requested size will be rounded up to the next power of two, but the usable space will be exactly that requested. Worst case, if a power-of-2 size is requested, half the ring space will be wasted. Without this flag set, the ring size requested must be a power of 2, and the usable space will be that size - 1.</dd>
</dl> <p><b>Returns</b></p>
<p>0 on success, or a negative value on error.</p> <h3>void rte_ring_free (struct <b>rte_ring</b> * r)</h3>
<p>De-allocate all memory used by the ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> Ring to free. If NULL then, the function does nothing.</p> <h3>struct <b>rte_ring</b> * rte_ring_create (const char * name, unsigned int count, int socket_id, unsigned int flags)</h3>
<p>Create a new ring named <i>name</i> in memory.</p>

<p>This function uses memzone_reserve() to allocate memory. Then it calls <b>rte_ring_init()</b> to initialize an empty ring.</p>

<p>The new ring size is set to <i>count</i>, which must be a power of two. The real usable ring size is <i>count-1</i> instead of <i>count</i> to differentiate a full ring from an empty ring.</p>

<p>The ring is added in RTE_TAILQ_RING list.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the ring.
<br/>
<i>count</i> The size of the ring (must be a power of 2, unless RING_F_EXACT_SZ is set in flags).
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.
<br/>
<i>flags</i> An OR of the following:</p><dl> 
<dt>•</dt> 
<dd>One of mutually exclusive flags that define producer behavior:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>RING_F_SP_ENQ: If this flag is set, the default behavior when using <b>rte_ring_enqueue()</b><b> or </b><b>rte_ring_enqueue_bulk()</b><b> is &quot;single-producer&quot;.</b></dd> 
<dt> •</dt> 
<dd>RING_F_MP_RTS_ENQ: If this flag is set, the default behavior when using <b>rte_ring_enqueue()</b><b> or </b><b>rte_ring_enqueue_bulk()</b><b> is &quot;multi-producer RTS mode&quot;.</b></dd> 
<dt> •</dt> 
<dd>RING_F_MP_HTS_ENQ: If this flag is set, the default behavior when using <b>rte_ring_enqueue()</b><b> or </b><b>rte_ring_enqueue_bulk()</b><b> is &quot;multi-producer HTS mode&quot;. If none of these flags is set, then default &quot;multi-producer&quot; behavior is selected.</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>One of mutually exclusive flags that define consumer behavior:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>RING_F_SC_DEQ: If this flag is set, the default behavior when using <b>rte_ring_dequeue()</b><b> or </b><b>rte_ring_dequeue_bulk()</b><b> is &quot;single-consumer&quot;. Otherwise, it is &quot;multi-consumers&quot;.</b></dd> 
<dt> •</dt> 
<dd>RING_F_MC_RTS_DEQ: If this flag is set, the default behavior when using <b>rte_ring_dequeue()</b><b> or </b><b>rte_ring_dequeue_bulk()</b><b> is &quot;multi-consumer RTS mode&quot;.</b></dd> 
<dt> •</dt> 
<dd>RING_F_MC_HTS_DEQ: If this flag is set, the default behavior when using <b>rte_ring_dequeue()</b><b> or </b><b>rte_ring_dequeue_bulk()</b><b> is &quot;multi-consumer HTS mode&quot;. If none of these flags is set, then default &quot;multi-consumer&quot; behavior is selected.</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>RING_F_EXACT_SZ: If this flag is set, the ring will hold exactly the requested number of entries, and the requested size will be rounded up to the next power of two, but the usable space will be exactly that requested. Worst case, if a power-of-2 size is requested, half the ring space will be wasted. Without this flag set, the ring size requested must be a power of 2, and the usable space will be that size - 1.</dd>
</dl> <p><b>Returns</b></p>
<p>On success, the pointer to the new allocated ring. NULL on error with rte_errno set appropriately. Possible errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>EINVAL - count provided is not a power of 2</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>struct <b>rte_ring</b> void rte_ring_dump (FILE * f, const struct <b>rte_ring</b> * r)</h3>
<p>Dump the status of the ring to a file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output
<br/>
<i>r</i> A pointer to the ring structure.</p> <h3>__rte_experimental void rte_ring_headtail_dump (FILE * f, const char * prefix, const struct <b>rte_ring_headtail</b> * r)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dump the status of a headtail to a file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output
<br/>
<i>prefix</i> A string to prefix each output line with
<br/>
<i>r</i> A pointer to a ring headtail structure.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_enqueue_bulk (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the ring (multi-producers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the producer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects enqueued, either 0 or n</p>
<p>Definition at line <b>246</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_sp_enqueue_bulk (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on a ring (NOT multi-producers safe).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects enqueued, either 0 or n</p>
<p>Definition at line <b>269</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_bulk (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on a ring.</p>

<p>This function calls the multi-producer or the single-producer version depending on the default behavior that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects enqueued, either 0 or n</p>
<p>Definition at line <b>296</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_mp_enqueue (struct <b>rte_ring</b> * r, void * obj) [static]</h3>
<p>Enqueue one object on a ring (multi-producers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the producer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj</i> A pointer to the object to be added.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects enqueued.</li> <li>-ENOBUFS: Not enough room in the ring to enqueue; no object is enqueued.</li>
</ul> <p>Definition at line <b>318</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_sp_enqueue (struct <b>rte_ring</b> * r, void * obj) [static]</h3>
<p>Enqueue one object on a ring (NOT multi-producers safe).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj</i> A pointer to the object to be added.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects enqueued.</li> <li>-ENOBUFS: Not enough room in the ring to enqueue; no object is enqueued.</li>
</ul> <p>Definition at line <b>335</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_enqueue (struct <b>rte_ring</b> * r, void * obj) [static]</h3>
<p>Enqueue one object on a ring.</p>

<p>This function calls the multi-producer or the single-producer version, depending on the default behaviour that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj</i> A pointer to the object to be added.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects enqueued.</li> <li>-ENOBUFS: Not enough room in the ring to enqueue; no object is enqueued.</li>
</ul> <p>Definition at line <b>356</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_dequeue_bulk (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring (multi-consumers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the consumer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects dequeued, either 0 or n</p>
<p>Definition at line <b>380</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_sc_dequeue_bulk (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring (NOT multi-consumers safe).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table, must be strictly positive.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects dequeued, either 0 or n</p>
<p>Definition at line <b>404</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_bulk (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring.</p>

<p>This function calls the multi-consumers or the single-consumer version, depending on the default behaviour that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects dequeued, either 0 or n</p>
<p>Definition at line <b>431</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_mc_dequeue (struct <b>rte_ring</b> * r, void ** obj_p) [static]</h3>
<p>Dequeue one object from a ring (multi-consumers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the consumer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_p</i> A pointer to a void * pointer (object) that will be filled.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects dequeued.</li> <li>-ENOENT: Not enough entries in the ring to dequeue; no object is dequeued.</li>
</ul> <p>Definition at line <b>454</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_sc_dequeue (struct <b>rte_ring</b> * r, void ** obj_p) [static]</h3>
<p>Dequeue one object from a ring (NOT multi-consumers safe).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_p</i> A pointer to a void * pointer (object) that will be filled.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects dequeued.</li> <li>-ENOENT: Not enough entries in the ring to dequeue, no object is dequeued.</li>
</ul> <p>Definition at line <b>472</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_dequeue (struct <b>rte_ring</b> * r, void ** obj_p) [static]</h3>
<p>Dequeue one object from a ring.</p>

<p>This function calls the multi-consumers or the single-consumer version depending on the default behaviour that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_p</i> A pointer to a void * pointer (object) that will be filled.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, objects dequeued.</li> <li>-ENOENT: Not enough entries in the ring to dequeue, no object is dequeued.</li>
</ul> <p>Definition at line <b>494</b> of file <b>rte_ring.h</b>.</p> <h3>void rte_ring_reset (struct <b>rte_ring</b> * r)</h3>
<p>Flush a ring.</p>

<p>This function flush all the elements in a ring</p>

<p><b>Warning</b></p>
<p>Make sure the ring is not in use while calling this function.</p>
<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p> <h3>unsigned int rte_ring_count (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Return the number of entries in a ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>The number of entries in the ring.</p>
<p>Definition at line <b>522</b> of file <b>rte_ring.h</b>.</p> <h3>unsigned int rte_ring_free_count (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Return the number of free entries in a ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>The number of free entries in the ring.</p>
<p>Definition at line <b>539</b> of file <b>rte_ring.h</b>.</p> <h3>int rte_ring_full (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Test if a ring is full.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p> <ul> <li>1: The ring is full.</li> <li>0: The ring is not full.</li>
</ul> <p>Definition at line <b>554</b> of file <b>rte_ring.h</b>.</p> <h3>int rte_ring_empty (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Test if a ring is empty.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p> <ul> <li>1: The ring is empty.</li> <li>0: The ring is not empty.</li>
</ul> <p>Definition at line <b>569</b> of file <b>rte_ring.h</b>.</p> <h3>unsigned int rte_ring_get_size (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Return the size of the ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>The size of the data store used by the ring. NOTE: this is not the same as the usable space in the ring. To query that use <b>rte_ring_get_capacity()</b><b>.</b></p>
<p>Definition at line <b>587</b> of file <b>rte_ring.h</b>.</p> <h3>unsigned int rte_ring_get_capacity (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Return the number of elements which can be stored in the ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>The usable size of the ring.</p>
<p>Definition at line <b>601</b> of file <b>rte_ring.h</b>.</p> <h3>enum <b>rte_ring_sync_type</b> rte_ring_get_prod_sync_type (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Return sync type used by producer in the ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>Producer sync type value.</p>
<p>Definition at line <b>615</b> of file <b>rte_ring.h</b>.</p> <h3>int rte_ring_is_prod_single (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Check is the ring for single producer.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>true if ring is SP, zero otherwise.</p>
<p>Definition at line <b>629</b> of file <b>rte_ring.h</b>.</p> <h3>enum <b>rte_ring_sync_type</b> rte_ring_get_cons_sync_type (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Return sync type used by consumer in the ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>Consumer sync type value.</p>
<p>Definition at line <b>643</b> of file <b>rte_ring.h</b>.</p> <h3>int rte_ring_is_cons_single (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Check is the ring for single consumer.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>true if ring is SC, zero otherwise.</p>
<p>Definition at line <b>657</b> of file <b>rte_ring.h</b>.</p> <h3>void rte_ring_list_dump (FILE * f)</h3>
<p>Dump the status of all rings on the console</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p> <h3>struct <b>rte_ring</b> * rte_ring_lookup (const char * name)</h3>
<p>Search a ring from its name</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the ring.</p>
<p><b>Returns</b></p>
<p>The pointer to the ring matching the name, or NULL if not found, with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_enqueue_burst (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the ring (multi-producers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the producer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects enqueued.</dd>
</dl> <p>Definition at line <b>701</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_sp_enqueue_burst (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on a ring (NOT multi-producers safe).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects enqueued.</dd>
</dl> <p>Definition at line <b>724</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_burst (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on a ring.</p>

<p>This function calls the multi-producer or the single-producer version depending on the default behavior that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects enqueued.</dd>
</dl> <p>Definition at line <b>751</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_dequeue_burst (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring (multi-consumers safe). When the request objects are more than the available objects, only dequeue the actual number of objects</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the consumer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects dequeued, 0 if ring is empty</dd>
</dl> <p>Definition at line <b>779</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_sc_dequeue_burst (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring (NOT multi-consumers safe).When the request objects are more than the available objects, only dequeue the actual number of objects</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects dequeued, 0 if ring is empty</dd>
</dl> <p>Definition at line <b>804</b> of file <b>rte_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_burst (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue multiple objects from a ring up to a maximum number.</p>

<p>This function calls the multi-consumers or the single-consumer version, depending on the default behaviour that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Number of objects dequeued</dd>
</dl> <p>Definition at line <b>831</b> of file <b>rte_ring.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
