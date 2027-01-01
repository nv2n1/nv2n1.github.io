---
title: "rte_event_ring_enqueue_burst(3)"
name: "rte_event_ring_enqueue_burst"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_ring_enqueue_burst/"
description: "rte_event_ring.h"
---

<p>rte_event_ring.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_ring.h&gt;
#include &lt;rte_ring_elem.h&gt;
#include 'rte_eventdev.h'</code></pre><h3>Data Structures</h3><p>struct rte_event_ring</p><h3>Functions</h3><pre><code>static __rte_always_inline unsigned int rte_event_ring_count (const struct rte_event_ring *r)
static __rte_always_inline unsigned int rte_event_ring_free_count (const struct rte_event_ring *r)
static __rte_always_inline unsigned int rte_event_ring_enqueue_bulk (struct rte_event_ring *r, const struct rte_event *events, unsigned int n, uint16_t *free_space)
static __rte_always_inline unsigned int rte_event_ring_dequeue_bulk (struct rte_event_ring *r, struct rte_event *events, unsigned int n, uint16_t *available)
static __rte_always_inline unsigned int rte_event_ring_enqueue_burst (struct rte_event_ring *r, const struct rte_event *events, unsigned int n, uint16_t *free_space)
static __rte_always_inline unsigned int rte_event_ring_dequeue_burst (struct rte_event_ring *r, struct rte_event *events, unsigned int n, uint16_t *available)
void rte_event_ring_free (struct rte_event_ring *r)
struct rte_event_ring * rte_event_ring_create (const char *name, unsigned int count, int socket_id, unsigned int flags) __rte_malloc __rte_dealloc(rte_event_ring_free
struct rte_event_ring struct rte_event_ring * rte_event_ring_lookup (const char *name)
static unsigned int rte_event_ring_get_size (const struct rte_event_ring *r)
static unsigned int rte_event_ring_get_capacity (const struct rte_event_ring *r)</code></pre><h2>Detailed Description</h2>
<p>RTE Event Ring</p>

<p>This provides a ring implementation for passing <b>rte_event</b> structures from one core to another.</p>
<p>Definition in file <b>rte_event_ring.h</b>.</p> <h2>Function Documentation</h2> <h3><b>__rte_always_inline</b> unsigned int rte_event_ring_count (const struct <b>rte_event_ring</b> * r) [static]</h3>
<p>Returns the number of events in the ring</p>

<p><b>Parameters</b></p>
<p><i>r</i> pointer to the event ring</p>
<p><b>Returns</b></p>
<p>the number of events in the ring</p>
<p>Definition at line <b>50</b> of file <b>rte_event_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_event_ring_free_count (const struct <b>rte_event_ring</b> * r) [static]</h3>
<p>Returns the amount of free space in the ring</p>

<p><b>Parameters</b></p>
<p><i>r</i> pointer to the event ring</p>
<p><b>Returns</b></p>
<p>the number of free slots in the ring, i.e. the number of events that can be successfully enqueued before dequeue must be called</p>
<p>Definition at line <b>65</b> of file <b>rte_event_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_event_ring_enqueue_bulk (struct <b>rte_event_ring</b> * r, const struct <b>rte_event</b> * events, unsigned int n, uint16_t * free_space) [static]</h3>
<p>Enqueue several objects on a ring.</p>

<p>This function calls the multi-producer or the single-producer version depending on the default behavior that was specified at ring creation time (see flags).</p>

<p><b>Parameters</b></p>
<p><i>r</i> pointer to the event ring
<br/>
<i>events</i> pointer to an array of struct <b>rte_event</b> objects
<br/>
<i>n</i> The number of events in the array to enqueue
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the ring after the enqueue operation has completed</p>
<p><b>Returns</b></p>
<p>the number of objects enqueued, either 0 or n</p>
<p>Definition at line <b>91</b> of file <b>rte_event_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_event_ring_dequeue_bulk (struct <b>rte_event_ring</b> * r, struct <b>rte_event</b> * events, unsigned int n, uint16_t * available) [static]</h3>
<p>Dequeue a set of events from a ring</p>

<p>Note: this API does not work with pointers to events, rather it copies the events themselves to the destination events buffer.</p>

<p><b>Parameters</b></p>
<p><i>r</i> pointer to the event ring
<br/>
<i>events</i> pointer to an array to hold the struct <b>rte_event</b> objects
<br/>
<i>n</i> number of events that can be held in the events array
<br/>
<i>available</i> if non-null, is updated to indicate the number of events remaining in the ring once the dequeue has completed</p>
<p><b>Returns</b></p>
<p>the number of objects dequeued, either 0 or n</p>
<p>Definition at line <b>127</b> of file <b>rte_event_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_event_ring_enqueue_burst (struct <b>rte_event_ring</b> * r, const struct <b>rte_event</b> * events, unsigned int n, uint16_t * free_space) [static]</h3>
<p>Enqueue a set of events onto a ring</p>

<p>Note: this API enqueues by copying the events themselves onto the ring, rather than just placing a pointer to each event onto the ring. This means that statically-allocated events can safely be enqueued by this API.</p>

<p><b>Parameters</b></p>
<p><i>r</i> pointer to the event ring
<br/>
<i>events</i> pointer to an array of struct <b>rte_event</b> objects
<br/>
<i>n</i> number of events in the array to enqueue
<br/>
<i>free_space</i> if non-null, is updated to indicate the amount of free space in the ring once the enqueue has completed.</p>
<p><b>Returns</b></p>
<p>the number of elements, n', enqueued to the ring, 0 &lt;= n' &lt;= n</p>
<p>Definition at line <b>165</b> of file <b>rte_event_ring.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_event_ring_dequeue_burst (struct <b>rte_event_ring</b> * r, struct <b>rte_event</b> * events, unsigned int n, uint16_t * available) [static]</h3>
<p>Dequeue a set of events from a ring</p>

<p>Note: this API does not work with pointers to events, rather it copies the events themselves to the destination events buffer.</p>

<p><b>Parameters</b></p>
<p><i>r</i> pointer to the event ring
<br/>
<i>events</i> pointer to an array to hold the struct <b>rte_event</b> objects
<br/>
<i>n</i> number of events that can be held in the events array
<br/>
<i>available</i> if non-null, is updated to indicate the number of events remaining in the ring once the dequeue has completed</p>
<p><b>Returns</b></p>
<p>the number of elements, n', dequeued from the ring, 0 &lt;= n' &lt;= n</p>
<p>Definition at line <b>201</b> of file <b>rte_event_ring.h</b>.</p> <h3>void rte_event_ring_free (struct <b>rte_event_ring</b> * r)</h3>
<p>De-allocate all memory used by the ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> Pointer to ring to created with <b>rte_event_ring_create()</b>. If r is NULL, no operation is performed.</p> <h3>struct <b>rte_event_ring</b> * rte_event_ring_create (const char * name, unsigned int count, int socket_id, unsigned int flags)</h3>
<p>Create an event ring structure</p>

<p>This function allocates memory and initializes an event ring inside that memory.</p>

<p><b>Parameters</b></p>
<p><i>name</i> name to be given to the ring
<br/>
<i>count</i> the number of elements to be stored in the ring. If the flag <b>RING_F_EXACT_SZ</b><b> is not set, this must be a power of 2, and the actual usable space in the ring will be </b>count - 1<b> entries. If the flag </b><b>RING_F_EXACT_SZ</b><b> is set, the this can be any value up to the ring size limit - 1, and the usable space will be exactly that requested.</b>
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.
<br/>
<i>flags</i> An OR of the following:</p><ul> <li>RING_F_SP_ENQ: If this flag is set, the default behavior when using <b>rte_ring_enqueue()</b><b> or </b><b>rte_ring_enqueue_bulk()</b><b> is &quot;single-producer&quot;. Otherwise, it is &quot;multi-producers&quot;.</b></li> <li>RING_F_SC_DEQ: If this flag is set, the default behavior when using <b>rte_ring_dequeue()</b><b> or </b><b>rte_ring_dequeue_bulk()</b><b> is &quot;single-consumer&quot;. Otherwise, it is &quot;multi-consumers&quot;.</b></li> <li>RING_F_EXACT_SZ: If this flag is set, the count parameter is to be taken as the exact usable size of the ring, and as such does not need to be a power of 2. The underlying ring memory should be a power-of-2 size greater than the count value.</li>
</ul> <p><b>Returns</b></p>
<p>On success, the pointer to the new allocated ring. NULL on error with rte_errno set appropriately. Possible errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>E_RTE_SECONDARY - function was called from a secondary process instance</li> <li>EINVAL - count provided is not a power of 2</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>struct <b>rte_event_ring</b> struct <b>rte_event_ring</b> * rte_event_ring_lookup (const char * name)</h3>
<p>Search for an event ring based on its name</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the ring.</p>
<p><b>Returns</b></p>
<p>The pointer to the ring matching the name, or NULL if not found, with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3>unsigned int rte_event_ring_get_size (const struct <b>rte_event_ring</b> * r) [inline], [static]</h3>
<p>Return the size of the event ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>The size of the data store used by the ring. NOTE: this is not the same as the usable space in the ring. To query that use <b>rte_ring_get_capacity()</b><b>.</b></p>
<p>Definition at line <b>328</b> of file <b>rte_event_ring.h</b>.</p> <h3>unsigned int rte_event_ring_get_capacity (const struct <b>rte_event_ring</b> * r) [inline], [static]</h3>
<p>Return the number of elements which can be stored in the event ring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the ring structure.</p>
<p><b>Returns</b></p>
<p>The usable size of the ring.</p>
<p>Definition at line <b>342</b> of file <b>rte_event_ring.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
