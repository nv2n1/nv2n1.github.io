---
title: "rte_ring_enqueue_zc_burst_elem_start(3)"
name: "rte_ring_enqueue_zc_burst_elem_start"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring_enqueue_zc_burst_elem_start/"
description: "rte_ring_peek_zc.h"
---

<p>rte_ring_peek_zc.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ring_peek_elem_pvt.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ring_zc_data</p><h3>Functions</h3><pre><code>static __rte_always_inline unsigned int rte_ring_enqueue_zc_bulk_elem_start (struct rte_ring *r, unsigned int esize, unsigned int n, struct rte_ring_zc_data *zcd, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_zc_bulk_start (struct rte_ring *r, unsigned int n, struct rte_ring_zc_data *zcd, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_zc_burst_elem_start (struct rte_ring *r, unsigned int esize, unsigned int n, struct rte_ring_zc_data *zcd, unsigned int *free_space)
static __rte_always_inline unsigned int rte_ring_enqueue_zc_burst_start (struct rte_ring *r, unsigned int n, struct rte_ring_zc_data *zcd, unsigned int *free_space)
static __rte_always_inline void rte_ring_enqueue_zc_elem_finish (struct rte_ring *r, unsigned int n)
static __rte_always_inline void rte_ring_enqueue_zc_finish (struct rte_ring *r, unsigned int n)
static __rte_always_inline unsigned int rte_ring_dequeue_zc_bulk_elem_start (struct rte_ring *r, unsigned int esize, unsigned int n, struct rte_ring_zc_data *zcd, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_zc_bulk_start (struct rte_ring *r, unsigned int n, struct rte_ring_zc_data *zcd, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_zc_burst_elem_start (struct rte_ring *r, unsigned int esize, unsigned int n, struct rte_ring_zc_data *zcd, unsigned int *available)
static __rte_always_inline unsigned int rte_ring_dequeue_zc_burst_start (struct rte_ring *r, unsigned int n, struct rte_ring_zc_data *zcd, unsigned int *available)
static __rte_always_inline void rte_ring_dequeue_zc_elem_finish (struct rte_ring *r, unsigned int n)
static __rte_always_inline void rte_ring_dequeue_zc_finish (struct rte_ring *r, unsigned int n)</code></pre><h2>Detailed Description</h2>
<p>It is not recommended to include this file directly. Please include &lt;<b>rte_ring_elem.h</b>&gt; instead.</p>

<p>Ring Peek Zero Copy APIs These APIs make it possible to split public enqueue/dequeue API into 3 parts:</p>
<ul> <li>enqueue/dequeue start</li> <li>copy data to/from the ring</li> <li>enqueue/dequeue finish Along with the advantages of the peek APIs, these APIs provide the ability to avoid copying of the data to temporary area (for ex: array of mbufs on the stack).</li>
</ul>
<p>Note that currently these APIs are available only for two sync modes: 1) Single Producer/Single Consumer (RTE_RING_SYNC_ST) 2) Serialized Producer/Serialized Consumer (RTE_RING_SYNC_MT_HTS). It is user's responsibility to create/init ring with appropriate sync modes selected.</p>

<p>Following are some examples showing the API usage. 1) struct elem_obj {uint64_t a; uint32_t b, c;}; struct elem_obj *obj;</p>

<p>// Create ring with sync type RTE_RING_SYNC_ST or RTE_RING_SYNC_MT_HTS // Reserve space on the ring n = rte_ring_enqueue_zc_bulk_elem_start(r, sizeof(elem_obj), 1, &amp;zcd, NULL);</p>

<p>// Produce the data directly on the ring memory obj = (struct elem_obj *)zcd-&gt;ptr1; obj-&gt;a = rte_get_a(); obj-&gt;b = rte_get_b(); obj-&gt;c = rte_get_c(); rte_ring_enqueue_zc_elem_finish(ring, n);</p>

<p>2) // Create ring with sync type RTE_RING_SYNC_ST or RTE_RING_SYNC_MT_HTS // Reserve space on the ring n = rte_ring_enqueue_zc_burst_start(r, 32, &amp;zcd, NULL);</p>

<p>// Pkt I/O core polls packets from the NIC if (n != 0) { nb_rx = rte_eth_rx_burst(portid, queueid, zcd-&gt;ptr1, zcd-&gt;n1); if (nb_rx == zcd-&gt;n1 &amp;&amp; n != zcd-&gt;n1) nb_rx = rte_eth_rx_burst(portid, queueid, zcd-&gt;ptr2, n - zcd-&gt;n1);</p>

<p>// Provide packets to the packet processing cores rte_ring_enqueue_zc_finish(r, nb_rx); }</p>

<p>Note that between <i>start</i> and <i>finish</i> none other thread can proceed with enqueue/dequeue operation till <i>finish</i> completes.</p>
<p>Definition in file <b>rte_ring_peek_zc.h</b>.</p> <h2>Function Documentation</h2> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_zc_bulk_elem_start (struct <b>rte_ring</b> * r, unsigned int esize, unsigned int n, struct <b>rte_ring_zc_data</b> * zcd, unsigned int * free_space) [static]</h3>
<p>Start to enqueue several objects on the ring. Note that no actual objects are put in the queue by this function, it just reserves space for the user on the ring. User has to copy objects into the queue using the returned pointers. User should call rte_ring_enqueue_zc_elem_finish to complete the enqueue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4.
<br/>
<i>n</i> The number of objects to add in the ring.
<br/>
<i>zcd</i> Structure containing the pointers and length of the space reserved on the ring storage.
<br/>
<i>free_space</i> If non-NULL, returns the amount of space in the ring after the reservation operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects that can be enqueued, either 0 or n</p>
<p>Definition at line <b>180</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_zc_bulk_start (struct <b>rte_ring</b> * r, unsigned int n, struct <b>rte_ring_zc_data</b> * zcd, unsigned int * free_space) [static]</h3>
<p>Start to enqueue several pointers to objects on the ring. Note that no actual pointers are put in the queue by this function, it just reserves space for the user on the ring. User has to copy pointers to objects into the queue using the returned pointers. User should call rte_ring_enqueue_zc_finish to complete the enqueue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to add in the ring.
<br/>
<i>zcd</i> Structure containing the pointers and length of the space reserved on the ring storage.
<br/>
<i>free_space</i> If non-NULL, returns the amount of space in the ring after the reservation operation has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects that can be enqueued, either 0 or n</p>
<p>Definition at line <b>210</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_zc_burst_elem_start (struct <b>rte_ring</b> * r, unsigned int esize, unsigned int n, struct <b>rte_ring_zc_data</b> * zcd, unsigned int * free_space) [static]</h3>
<p>Start to enqueue several objects on the ring. Note that no actual objects are put in the queue by this function, it just reserves space for the user on the ring. User has to copy objects into the queue using the returned pointers. User should call rte_ring_enqueue_zc_elem_finish to complete the enqueue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4.
<br/>
<i>n</i> The number of objects to add in the ring.
<br/>
<i>zcd</i> Structure containing the pointers and length of the space reserved on the ring storage.
<br/>
<i>free_space</i> If non-NULL, returns the amount of space in the ring after the reservation operation has finished.</p>
<p><b>Returns</b></p>
<p>The actual number of objects that can be enqueued.</p>
<p>Definition at line <b>241</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_enqueue_zc_burst_start (struct <b>rte_ring</b> * r, unsigned int n, struct <b>rte_ring_zc_data</b> * zcd, unsigned int * free_space) [static]</h3>
<p>Start to enqueue several pointers to objects on the ring. Note that no actual pointers are put in the queue by this function, it just reserves space for the user on the ring. User has to copy pointers to objects into the queue using the returned pointers. User should call rte_ring_enqueue_zc_finish to complete the enqueue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to add in the ring.
<br/>
<i>zcd</i> Structure containing the pointers and length of the space reserved on the ring storage.
<br/>
<i>free_space</i> If non-NULL, returns the amount of space in the ring after the reservation operation has finished.</p>
<p><b>Returns</b></p>
<p>The actual number of objects that can be enqueued.</p>
<p>Definition at line <b>271</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ring_enqueue_zc_elem_finish (struct <b>rte_ring</b> * r, unsigned int n) [static]</h3>
<p>Complete enqueuing several objects on the ring. Note that number of objects to enqueue should not exceed previous enqueue_start return value.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to add to the ring.</p>
<p>Definition at line <b>289</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ring_enqueue_zc_finish (struct <b>rte_ring</b> * r, unsigned int n) [static]</h3>
<p>Complete enqueuing several pointers to objects on the ring. Note that number of objects to enqueue should not exceed previous enqueue_start return value.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of pointers to objects to add to the ring.</p>
<p>Definition at line <b>321</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_zc_bulk_elem_start (struct <b>rte_ring</b> * r, unsigned int esize, unsigned int n, struct <b>rte_ring_zc_data</b> * zcd, unsigned int * available) [static]</h3>
<p>Start to dequeue several objects from the ring. Note that no actual objects are copied from the queue by this function. User has to copy objects from the queue using the returned pointers. User should call rte_ring_dequeue_zc_elem_finish to complete the dequeue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4.
<br/>
<i>n</i> The number of objects to remove from the ring.
<br/>
<i>zcd</i> Structure containing the pointers and length of the space reserved on the ring storage.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects that can be dequeued, either 0 or n.</p>
<p>Definition at line <b>387</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_zc_bulk_start (struct <b>rte_ring</b> * r, unsigned int n, struct <b>rte_ring_zc_data</b> * zcd, unsigned int * available) [static]</h3>
<p>Start to dequeue several pointers to objects from the ring. Note that no actual pointers are removed from the queue by this function. User has to copy pointers to objects from the queue using the returned pointers. User should call rte_ring_dequeue_zc_finish to complete the dequeue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to remove from the ring.
<br/>
<i>zcd</i> Structure containing the pointers and length of the space reserved on the ring storage.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The number of objects that can be dequeued, either 0 or n.</p>
<p>Definition at line <b>416</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_zc_burst_elem_start (struct <b>rte_ring</b> * r, unsigned int esize, unsigned int n, struct <b>rte_ring_zc_data</b> * zcd, unsigned int * available) [static]</h3>
<p>Start to dequeue several objects from the ring. Note that no actual objects are copied from the queue by this function. User has to copy objects from the queue using the returned pointers. User should call rte_ring_dequeue_zc_elem_finish to complete the dequeue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>esize</i> The size of ring element, in bytes. It must be a multiple of 4. This must be the same value used while creating the ring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to dequeue from the ring.
<br/>
<i>zcd</i> Structure containing the pointers and length of the space reserved on the ring storage.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The actual number of objects that can be dequeued.</p>
<p>Definition at line <b>448</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_ring_dequeue_zc_burst_start (struct <b>rte_ring</b> * r, unsigned int n, struct <b>rte_ring_zc_data</b> * zcd, unsigned int * available) [static]</h3>
<p>Start to dequeue several pointers to objects from the ring. Note that no actual pointers are removed from the queue by this function. User has to copy pointers to objects from the queue using the returned pointers. User should call rte_ring_dequeue_zc_finish to complete the dequeue operation.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to remove from the ring.
<br/>
<i>zcd</i> Structure containing the pointers and length of the space reserved on the ring storage.
<br/>
<i>available</i> If non-NULL, returns the number of remaining ring entries after the dequeue has finished.</p>
<p><b>Returns</b></p>
<p>The actual number of objects that can be dequeued.</p>
<p>Definition at line <b>477</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ring_dequeue_zc_elem_finish (struct <b>rte_ring</b> * r, unsigned int n) [static]</h3>
<p>Complete dequeuing several objects from the ring. Note that number of objects to dequeued should not exceed previous dequeue_start return value.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to remove from the ring.</p>
<p>Definition at line <b>495</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ring_dequeue_zc_finish (struct <b>rte_ring</b> * r, unsigned int n) [static]</h3>
<p>Complete dequeuing several objects from the ring. Note that number of objects to dequeued should not exceed previous dequeue_start return value.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.
<br/>
<i>n</i> The number of objects to remove from the ring.</p>
<p>Definition at line <b>527</b> of file <b>rte_ring_peek_zc.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
