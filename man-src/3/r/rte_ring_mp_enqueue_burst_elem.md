---
title: "rte_ring_mp_enqueue_burst_elem(3)"
name: "rte_ring_mp_enqueue_burst_elem"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring_mp_enqueue_burst_elem/"
description: "rte_ring_elem.h"
---

<p>rte_ring_elem.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ring_core.h&gt;
#include &lt;rte_ring_elem_pvt.h&gt;
#include &lt;rte_ring_hts.h&gt;
#include &lt;rte_ring_rts.h&gt;
#include &lt;rte_ring_peek.h&gt;
#include &lt;rte_ring_peek_zc.h&gt;
#include &lt;rte_ring.h&gt;</code></pre><h3>Functions</h3><pre><code>ssize_t rte_ring_get_memsize_elem (unsigned int esize, unsigned int count)
struct rte_ring * rte_ring_create_elem (const char *name, unsigned int esize, unsigned int count, int socket_id, unsigned int flags)
static __rte_always_inline unsigned int rte_ring_mp_enqueue_bulk_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_sp_enqueue_bulk_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_bulk_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline int rte_ring_mp_enqueue_elem (struct rte_ring *r, void *obj, unsigned int esize)
static __rte_always_inline int rte_ring_sp_enqueue_elem (struct rte_ring *r, void *obj, unsigned int esize)
static __rte_always_inline int rte_ring_enqueue_elem (struct rte_ring *r, void *obj, unsigned int esize)
static __rte_always_inline unsigned int rte_ring_mc_dequeue_bulk_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_sc_dequeue_bulk_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_bulk_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline int rte_ring_mc_dequeue_elem (struct rte_ring *r, void *obj_p, unsigned int esize)
static __rte_always_inline int rte_ring_sc_dequeue_elem (struct rte_ring *r, void *obj_p, unsigned int esize)
static __rte_always_inline int rte_ring_dequeue_elem (struct rte_ring *r, void *obj_p, unsigned int esize)
static __rte_always_inline unsigned int rte_ring_mp_enqueue_burst_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_sp_enqueue_burst_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_burst_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_dequeue_burst_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_sc_dequeue_burst_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_burst_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)</code></pre><h2>Detailed Description</h2>
<p>RTE Ring with user defined element size</p>
<p>Definition in file <b>rte_ring_elem.h</b>.</p> <h2>Function Documentation</h2> <h3>ssize_t rte_ring_get_memsize_elem (unsigned int esize, unsigned int count)</h3>
<p>Calculate the memory size needed for a ring with given element size</p>

<p>This function returns the number of bytes needed for a ring, given the number of elements in it and the size of the element. This value is the sum of the size of the structure <b>rte_ring</b> and the size of the memory needed for storing the elements. The value is aligned to a cache line size.</p>

<p><b>Parameters</b></p>
<p><i>esize</i> The size of ring element, in bytes. It must be a multiple of 4.
<br/>
<i>count</i> The number of elements in the ring (must be a power of 2).</p>
<p><b>Returns</b></p> <ul> <li>The memory size needed for the ring on success.</li> <li>-EINVAL - esize is not a multiple of 4 or count provided is not a power of 2.</li>
</ul> <h3>struct <b>rte_ring</b> * rte_ring_create_elem (const char * name, unsigned int esize, unsigned int count, int socket_id, unsigned int flags)</h3>
<p>Create a new ring named <i>name</i> that stores elements with given size.</p>

<p>This function uses memzone_reserve() to allocate memory. Then it calls <b>rte_ring_init()</b> to initialize an empty ring.</p>

<p>The new ring size is set to <i>count</i>, which must be a power of two. Water marking is disabled by default. The real usable ring size is <i>count-1</i> instead of <i>count</i> to differentiate a full ring from an empty ring.</p>

<p>The ring is added in RTE_TAILQ_RING list.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the ring.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4.
<br/>
<i>count</i> The number of elements in the ring (must be a power of 2).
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
</dl> <p><b>Returns</b></p>
<p>On success, the pointer to the new allocated ring. NULL on error with rte_errno set appropriately. Possible errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>EINVAL - esize is not a multiple of 4 or count provided is not a power of 2.</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_enqueue_bulk_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the ring (multi-producers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the producer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects enqueued, either 0 or n</p>
<p>Definition at line <b>127</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_sp_enqueue_bulk_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on a ring</p>

<p><b>Warning</b></p>
<p>This API is NOT multi-producers safe</p>
<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects enqueued, either 0 or n</p>
<p>Definition at line <b>156</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_bulk_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on a ring.</p>

<p>This function calls the multi-producer or the single-producer version depending on the default behavior that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects enqueued, either 0 or n</p>
<p>Definition at line <b>190</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_mp_enqueue_elem (struct <b>rte_ring</b> * r, void * obj, unsigned int esize) [static]</h3>
<p>Enqueue one object on a ring (multi-producers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the producer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj</i> A pointer to the object to be added.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects enqueued.</li> <li>-ENOBUFS: Not enough room in the ring to enqueue; no object is enqueued.</li>
</ul> <p>Definition at line <b>234</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_sp_enqueue_elem (struct <b>rte_ring</b> * r, void * obj, unsigned int esize) [static]</h3>
<p>Enqueue one object on a ring</p>

<p><b>Warning</b></p>
<p>This API is NOT multi-producers safe</p>
<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj</i> A pointer to the object to be added.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects enqueued.</li> <li>-ENOBUFS: Not enough room in the ring to enqueue; no object is enqueued.</li>
</ul> <p>Definition at line <b>258</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_enqueue_elem (struct <b>rte_ring</b> * r, void * obj, unsigned int esize) [static]</h3>
<p>Enqueue one object on a ring.</p>

<p>This function calls the multi-producer or the single-producer version, depending on the default behaviour that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj</i> A pointer to the object to be added.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects enqueued.</li> <li>-ENOBUFS: Not enough room in the ring to enqueue; no object is enqueued.</li>
</ul> <p>Definition at line <b>284</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_dequeue_bulk_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring (multi-consumers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the consumer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects dequeued, either 0 or n</p>
<p>Definition at line <b>313</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_sc_dequeue_bulk_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring (NOT multi-consumers safe).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table, must be strictly positive.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects dequeued, either 0 or n</p>
<p>Definition at line <b>341</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_bulk_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring.</p>

<p>This function calls the multi-consumers or the single-consumer version, depending on the default behaviour that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects dequeued, either 0 or n</p>
<p>Definition at line <b>372</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_mc_dequeue_elem (struct <b>rte_ring</b> * r, void * obj_p, unsigned int esize) [static]</h3>
<p>Dequeue one object from a ring (multi-consumers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the consumer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_p</i> A pointer to the object that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects dequeued.</li> <li>-ENOENT: Not enough entries in the ring to dequeue; no object is dequeued.</li>
</ul> <p>Definition at line <b>417</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_sc_dequeue_elem (struct <b>rte_ring</b> * r, void * obj_p, unsigned int esize) [static]</h3>
<p>Dequeue one object from a ring (NOT multi-consumers safe).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_p</i> A pointer to the object that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; objects dequeued.</li> <li>-ENOENT: Not enough entries in the ring to dequeue, no object is dequeued.</li>
</ul> <p>Definition at line <b>441</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_ring_dequeue_elem (struct <b>rte_ring</b> * r, void * obj_p, unsigned int esize) [static]</h3>
<p>Dequeue one object from a ring.</p>

<p>This function calls the multi-consumers or the single-consumer version depending on the default behaviour that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_p</i> A pointer to the object that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, objects dequeued.</li> <li>-ENOENT: Not enough entries in the ring to dequeue, no object is dequeued.</li>
</ul> <p>Definition at line <b>469</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_enqueue_burst_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the ring (multi-producers safe).</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the producer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects enqueued.</dd>
</dl> <p>Definition at line <b>498</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_sp_enqueue_burst_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on a ring</p>

<p><b>Warning</b></p>
<p>This API is NOT multi-producers safe</p>
<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects enqueued.</dd>
</dl> <p>Definition at line <b>527</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_burst_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on a ring.</p>

<p>This function calls the multi-producer or the single-producer version depending on the default behavior that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects enqueued.</dd>
</dl> <p>Definition at line <b>558</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_dequeue_burst_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring (multi-consumers safe). When the request objects are more than the available objects, only dequeue the actual number of objects</p>

<p>This function uses a &quot;compare and set&quot; instruction to move the consumer index atomically.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects dequeued, 0 if ring is empty</dd>
</dl> <p>Definition at line <b>608</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_sc_dequeue_burst_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from a ring (NOT multi-consumers safe).When the request objects are more than the available objects, only dequeue the actual number of objects</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n: Actual number of objects dequeued, 0 if ring is empty</dd>
</dl> <p>Definition at line <b>637</b> of file <b>rte_ring_elem.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_burst_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue multiple objects from a ring up to a maximum number.</p>

<p>This function calls the multi-consumers or the single-consumer version, depending on the default behaviour that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects that will be filled.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Number of objects dequeued</dd>
</dl> <p>Definition at line <b>668</b> of file <b>rte_ring_elem.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
