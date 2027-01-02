---
title: "rte_ring_dequeue_burst_elem_start(3)"
name: "rte_ring_dequeue_burst_elem_start"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring_dequeue_burst_elem_start/"
description: "rte_ring_peek.h"
---

<p>rte_ring_peek.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ring_peek_elem_pvt.h&gt;</code></pre><h3>Functions</h3><pre><code>static __rte_always_inline unsigned int rte_ring_enqueue_bulk_elem_start (struct rte_ring *r, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_bulk_start (struct rte_ring *r, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_burst_elem_start (struct rte_ring *r, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_burst_start (struct rte_ring *r, unsigned int n, unsigned int *free_space)
static __rte_always_inline void rte_ring_enqueue_elem_finish (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n)
static __rte_always_inline void rte_ring_enqueue_finish (struct rte_ring *r, void *const *obj_table, unsigned int n)
static __rte_always_inline unsigned int rte_ring_dequeue_bulk_elem_start (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_bulk_start (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_burst_elem_start (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_burst_start (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline void rte_ring_dequeue_elem_finish (struct rte_ring *r, unsigned int n)
static __rte_always_inline void rte_ring_dequeue_finish (struct rte_ring *r, unsigned int n)</code></pre><h2>Detailed Description</h2>
<p>It is not recommended to include this file directly. Please include &lt;<b>rte_ring_elem.h</b>&gt; instead.</p>

<p>Ring Peek API Introduction of <b>rte_ring</b> with serialized producer/consumer (HTS sync mode) makes possible to split public enqueue/dequeue API into two phases:</p>
<ul> <li>enqueue/dequeue start</li> <li>enqueue/dequeue finish That allows user to inspect objects in the ring without removing them from it (aka MT safe peek). Note that right now this new API is available only for two sync modes: 1) Single Producer/Single Consumer (RTE_RING_SYNC_ST) 2) Serialized Producer/Serialized Consumer (RTE_RING_SYNC_MT_HTS). It is a user responsibility to create/init ring with appropriate sync modes selected. As an example: // read 1 elem from the ring: n = rte_ring_dequeue_bulk_start(ring, &amp;obj, 1, NULL); if (n != 0) { //examine object if (object_examine(obj) == KEEP) //decided to keep it in the ring. rte_ring_dequeue_finish(ring, 0); else //decided to remove it from the ring. rte_ring_dequeue_finish(ring, n); } Note that between <i>start</i> and <i>finish</i> none other thread can proceed with enqueue(/dequeue) operation till <i>finish</i> completes.</li>
</ul>
<p>Definition in file <b>rte_ring_peek.h</b>.</p> <h2>Function Documentation</h2> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_bulk_elem_start (struct <b>rte_ring</b> * r, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Start to enqueue several objects on the ring. Note that no actual objects are put in the queue by this function, it just reserves for user such ability. User has to call appropriate enqueue_elem_finish() to copy objects into the queue and complete given enqueue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects that can be enqueued, either 0 or n</p>
<p>Definition at line <b>70</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_bulk_start (struct <b>rte_ring</b> * r, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Start to enqueue several objects on the ring. Note that no actual objects are put in the queue by this function, it just reserves for user such ability. User has to call appropriate enqueue_finish() to copy objects into the queue and complete given enqueue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects that can be enqueued, either 0 or n</p>
<p>Definition at line <b>95</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_burst_elem_start (struct <b>rte_ring</b> * r, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Start to enqueue several objects on the ring. Note that no actual objects are put in the queue by this function, it just reserves for user such ability. User has to call appropriate enqueue_elem_finish() to copy objects into the queue and complete given enqueue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>Actual number of objects that can be enqueued.</p>
<p>Definition at line <b>119</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_burst_start (struct <b>rte_ring</b> * r, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Start to enqueue several objects on the ring. Note that no actual objects are put in the queue by this function, it just reserves for user such ability. User has to call appropriate enqueue_finish() to copy objects into the queue and complete given enqueue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to add in the ring from the obj_table.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has finished.</p>
<p><b>Returns</b></p>
<p>Actual number of objects that can be enqueued.</p>
<p>Definition at line <b>144</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ring_enqueue_elem_finish (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n) [static]</h3>
<p>Complete to enqueue several objects on the ring. Note that number of objects to enqueue should not exceed previous enqueue_start return value.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add to the ring from the obj_table.</p>
<p>Definition at line <b>167</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ring_enqueue_finish (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n) [static]</h3>
<p>Complete to enqueue several objects on the ring. Note that number of objects to enqueue should not exceed previous enqueue_start return value.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of objects.
<br/>
<i>n</i> The number of objects to add to the ring from the obj_table.</p>
<p>Definition at line <b>206</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_bulk_elem_start (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Start to dequeue several objects from the ring. Note that user has to call appropriate dequeue_finish() to complete given dequeue operation and actually remove objects the ring.</p>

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
<p>The number of objects dequeued, either 0 or n.</p>
<p>Definition at line <b>234</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_bulk_start (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Start to dequeue several objects from the ring. Note that user has to call appropriate dequeue_finish() to complete given dequeue operation and actually remove objects the ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>Actual number of objects dequeued.</p>
<p>Definition at line <b>259</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_burst_elem_start (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Start to dequeue several objects from the ring. Note that user has to call appropriate dequeue_finish() to complete given dequeue operation and actually remove objects the ring.</p>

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
<p>The actual number of objects dequeued.</p>
<p>Definition at line <b>288</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_burst_start (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Start to dequeue several objects from the ring. Note that user has to call appropriate dequeue_finish() to complete given dequeue operation and actually remove objects the ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects) that will be filled.
<br/>
<i>n</i> The number of objects to dequeue from the ring to the obj_table.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The actual number of objects dequeued.</p>
<p>Definition at line <b>313</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ring_dequeue_elem_finish (struct <b>rte_ring</b> * r, unsigned int n) [static]</h3>
<p>Complete to dequeue several objects from the ring. Note that number of objects to dequeue should not exceed previous dequeue_start return value.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to remove from the ring.</p>
<p>Definition at line <b>331</b> of file <b>rte_ring_peek.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ring_dequeue_finish (struct <b>rte_ring</b> * r, unsigned int n) [static]</h3>
<p>Complete to dequeue several objects from the ring. Note that number of objects to dequeue should not exceed previous dequeue_start return value.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to remove from the ring.</p>
<p>Definition at line <b>363</b> of file <b>rte_ring_peek.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
