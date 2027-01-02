---
title: "rte_ring_mp_hts_enqueue_burst_elem(3)"
name: "rte_ring_mp_hts_enqueue_burst_elem"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring_mp_hts_enqueue_burst_elem/"
description: "rte_ring_hts.h"
---

<p>rte_ring_hts.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ring_hts_elem_pvt.h&gt;</code></pre><h3>Functions</h3><pre><code>static __rte_always_inline unsigned int rte_ring_mp_hts_enqueue_bulk_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_hts_dequeue_bulk_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_mp_hts_enqueue_burst_elem (struct rte_ring *r, const void *obj_table, unsigned int esize, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_hts_dequeue_burst_elem (struct rte_ring *r, void *obj_table, unsigned int esize, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_mp_hts_enqueue_bulk (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_hts_dequeue_bulk (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_mp_hts_enqueue_burst (struct rte_ring *r, void *const *obj_table, unsigned int n, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_mc_hts_dequeue_burst (struct rte_ring *r, void **obj_table, unsigned int n, unsigned int *available)</code></pre><h2>Detailed Description</h2>
<p>It is not recommended to include this file directly. Please include &lt;<b>rte_ring.h</b>&gt; instead.</p>

<p>Contains functions for serialized, aka Head-Tail Sync (HTS) ring mode. In that mode enqueue/dequeue operation is fully serialized: at any given moment only one enqueue/dequeue operation can proceed. This is achieved by allowing a thread to proceed with changing head.value only when head.value == tail.value. Both head and tail values are updated atomically (as one 64-bit value). To achieve that 64-bit CAS is used by head update routine.</p>
<p>Definition in file <b>rte_ring_hts.h</b>.</p> <h2>Function Documentation</h2> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_hts_enqueue_bulk_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the HTS ring (multi-producers safe).</p>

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
<p>Definition at line <b>53</b> of file <b>rte_ring_hts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_hts_dequeue_bulk_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from an HTS ring (multi-consumers safe).</p>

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
<p>Definition at line <b>80</b> of file <b>rte_ring_hts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_hts_enqueue_burst_elem (struct <b>rte_ring</b> * r, const void * obj_table, unsigned int esize, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the HTS ring (multi-producers safe).</p>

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
</dl> <p>Definition at line <b>107</b> of file <b>rte_ring_hts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_hts_dequeue_burst_elem (struct <b>rte_ring</b> * r, void * obj_table, unsigned int esize, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from an HTS ring (multi-consumers safe). When the requested objects are more than the available objects, only dequeue the actual number of objects.</p>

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
</dl> <p>Definition at line <b>136</b> of file <b>rte_ring_hts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_hts_enqueue_bulk (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the HTS ring (multi-producers safe).</p>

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
<p>Definition at line <b>159</b> of file <b>rte_ring_hts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_hts_dequeue_bulk (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from an HTS ring (multi-consumers safe).</p>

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
<p>Definition at line <b>182</b> of file <b>rte_ring_hts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mp_hts_enqueue_burst (struct <b>rte_ring</b> * r, void *const * obj_table, unsigned int n, unsigned int * free_space) [static]</h3>
<p>Enqueue several objects on the HTS ring (multi-producers safe).</p>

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
</dl> <p>Definition at line <b>205</b> of file <b>rte_ring_hts.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_mc_hts_dequeue_burst (struct <b>rte_ring</b> * r, void ** obj_table, unsigned int n, unsigned int * available) [static]</h3>
<p>Dequeue several objects from an HTS ring (multi-consumers safe). When the requested objects are more than the available objects, only dequeue the actual number of objects.</p>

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
</dl> <p>Definition at line <b>230</b> of file <b>rte_ring_hts.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
