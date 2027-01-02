---
title: "rte_ring_mp_rts_enqueue_burst_elem(3)"
name: "rte_ring_mp_rts_enqueue_burst_elem"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring_mp_rts_enqueue_burst_elem/"
description: "rte_ring_rts.h"
---

<p>rte_ring_rts.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ring_rts_elem_pvt.h&gt;</code></pre><h3>Functions</h3><pre><code>static __rte_always_inline unsigned int rte_ring_mp_rts_enqueue_bulk_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_rts_dequeue_bulk_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_mp_rts_enqueue_burst_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_rts_dequeue_burst_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_mp_rts_enqueue_bulk (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_rts_dequeue_bulk (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_mp_rts_enqueue_burst (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_rts_dequeue_burst (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static uint32_t rte_ring_get_prod_htd_max (const struct rte_ring *r)
static int rte_ring_set_prod_htd_max (struct rte_ring *r, uint32_t v)
static uint32_t rte_ring_get_cons_htd_max (const struct rte_ring *r)
static int rte_ring_set_cons_htd_max (struct rte_ring *r, uint32_t v)</code></pre><h2>Detailed Description</h2>
<p>It is not recommended to include this file directly. Please include &lt;<b>rte_ring.h</b>&gt; instead.</p>

<p>Contains functions for Relaxed Tail Sync (RTS) ring mode. The main idea remains the same as for our original MP/MC synchronization mechanism. The main difference is that tail value is increased not by every thread that finished enqueue/dequeue, but only by the current last one doing enqueue/dequeue. That allows threads to skip spinning on tail value, leaving actual tail value change to last thread at a given instance. RTS requires 2 64-bit CAS for each enqueue(/dequeue) operation: one for head update, second for tail update. As a gain it allows thread to avoid spinning/waiting on tail value. In comparison original MP/MC algorithm requires one 32-bit CAS for head update and waiting/spinning on tail value.</p>

<p>Brief outline:</p>
<ul> <li>introduce update counter (cnt) for both head and tail.</li> <li>increment head.cnt for each head.value update</li> <li>write head.value and head.cnt atomically (64-bit CAS)</li> <li>move tail.value ahead only when tail.cnt + 1 == head.cnt (indicating that this is the last thread updating the tail)</li> <li>increment tail.cnt when each enqueue/dequeue op finishes (no matter if tail.value going to change or not)</li> <li>write tail.value and tail.cnt atomically (64-bit CAS)</li>
</ul>
<p>To avoid producer/consumer starvation:</p>
<dl> 
<dt>•</dt> 
<dd>limit max allowed distance between head and tail value (HTD_MAX). I.E. thread is allowed to proceed with changing head.value, only when: head.value - tail.value &lt;= HTD_MAX HTD_MAX is an optional parameter. With HTD_MAX == 0 we'll have fully serialized ring - i.e. only one thread at a time will be able to enqueue/dequeue to/from the ring. With HTD_MAX &gt;= ring.capacity - no limitation. By default HTD_MAX == ring.capacity / 8.</dd>
</dl>
<p>Definition in file <b>rte_ring_rts.h</b>.</p> <h2>Function Documentation</h2> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_rts_enqueue_bulk_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the RTS ring (multi-producers safe).</p>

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
<p>Definition at line <b>80</b> of file <b>rte_ring_rts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_rts_dequeue_bulk_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from an RTS ring (multi-consumers safe).</p>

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
<p>Definition at line <b>107</b> of file <b>rte_ring_rts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_rts_enqueue_burst_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the RTS ring (multi-producers safe).</p>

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
</dl> <p>Definition at line <b>134</b> of file <b>rte_ring_rts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_rts_dequeue_burst_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from an RTS ring (multi-consumers safe). When the requested objects are more than the available objects, only dequeue the actual number of objects.</p>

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
</dl> <p>Definition at line <b>163</b> of file <b>rte_ring_rts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_rts_enqueue_bulk (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the RTS ring (multi-producers safe).</p>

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
<p>Definition at line <b>186</b> of file <b>rte_ring_rts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_rts_dequeue_bulk (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from an RTS ring (multi-consumers safe).</p>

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
<p>Definition at line <b>209</b> of file <b>rte_ring_rts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_rts_enqueue_burst (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the RTS ring (multi-producers safe).</p>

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
</dl> <p>Definition at line <b>232</b> of file <b>rte_ring_rts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_rts_dequeue_burst (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from an RTS ring (multi-consumers safe). When the requested objects are more than the available objects, only dequeue the actual number of objects.</p>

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
</dl> <p>Definition at line <b>257</b> of file <b>rte_ring_rts.h</b>.</p> <h3>uint32_t rte_ring_get_prod_htd_max (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Return producer max Head-Tail-Distance (HTD).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>Producer HTD value, if producer is set in appropriate sync mode, or UINT32_MAX otherwise.</p>
<p>Definition at line <b>274</b> of file <b>rte_ring_rts.h</b>.</p> <h3>int rte_ring_set_prod_htd_max (struct <b>rte_ring</b> * r, uint32_t v) [inline], [static]</h3>
<p>Set producer max Head-Tail-Distance (HTD). Note that producer has to use appropriate sync mode (RTS).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>v</i> new HTD value to setup.</p>
<p><b>Returns</b></p>
<p>Zero on success, or negative error code otherwise.</p>
<p>Definition at line <b>293</b> of file <b>rte_ring_rts.h</b>.</p> <h3>uint32_t rte_ring_get_cons_htd_max (const struct <b>rte_ring</b> * r) [inline], [static]</h3>
<p>Return consumer max Head-Tail-Distance (HTD).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>Consumer HTD value, if consumer is set in appropriate sync mode, or UINT32_MAX otherwise.</p>
<p>Definition at line <b>312</b> of file <b>rte_ring_rts.h</b>.</p> <h3>int rte_ring_set_cons_htd_max (struct <b>rte_ring</b> * r, uint32_t v) [inline], [static]</h3>
<p>Set consumer max Head-Tail-Distance (HTD). Note that consumer has to use appropriate sync mode (RTS).</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>v</i> new HTD value to setup.</p>
<p><b>Returns</b></p>
<p>Zero on success, or negative error code otherwise.</p>
<p>Definition at line <b>331</b> of file <b>rte_ring_rts.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
