---
title: "rte_reorder_memory_footprint_get(3)"
name: "rte_reorder_memory_footprint_get"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_reorder_memory_footprint_get/"
description: "rte_reorder.h"
---

<p>rte_reorder.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_mbuf_dyn.h&gt;</code></pre><h3>Functions</h3><pre><code>static __rte_experimental rte_reorder_seqn_t * rte_reorder_seqn (struct rte_mbuf *mbuf)
void rte_reorder_free (struct rte_reorder_buffer *b)
struct rte_reorder_buffer * rte_reorder_create (const char *name, unsigned int socket_id, unsigned int size) __rte_malloc __rte_dealloc(rte_reorder_free
struct rte_reorder_buffer struct rte_reorder_buffer * rte_reorder_init (struct rte_reorder_buffer *b, unsigned int bufsize, const char *name, unsigned int size)
struct rte_reorder_buffer * rte_reorder_find_existing (const char *name)
void rte_reorder_reset (struct rte_reorder_buffer *b)
int rte_reorder_insert (struct rte_reorder_buffer *b, struct rte_mbuf *mbuf)
unsigned int rte_reorder_drain (struct rte_reorder_buffer *b, struct rte_mbuf **mbufs, unsigned max_mbufs)
__rte_experimental unsigned int rte_reorder_drain_up_to_seqn (struct rte_reorder_buffer *b, struct rte_mbuf **mbufs, unsigned int max_mbufs, rte_reorder_seqn_t seqn)
__rte_experimental unsigned int rte_reorder_min_seqn_set (struct rte_reorder_buffer *b, rte_reorder_seqn_t min_seqn)
__rte_experimental unsigned int rte_reorder_memory_footprint_get (unsigned int size)</code></pre><h2>Detailed Description</h2>
<p>RTE reorder</p>

<p>Reorder library is a component which is designed to provide ordering of out of ordered packets based on sequence number present in mbuf.</p>
<p>Definition in file <b>rte_reorder.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental rte_reorder_seqn_t * rte_reorder_seqn (struct <b>rte_mbuf</b> * mbuf) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Read reorder sequence number from mbuf.</p>

<p><b>Parameters</b></p>
<p><i>mbuf</i> Structure to read from.</p>
<p><b>Returns</b></p>
<p>pointer to reorder sequence number.</p>
<p>Definition at line <b>42</b> of file <b>rte_reorder.h</b>.</p> <h3>void rte_reorder_free (struct rte_reorder_buffer * b)</h3>
<p>Free reorder buffer instance.</p>

<p><b>Parameters</b></p>
<p><i>b</i> Pointer to reorder buffer instance. If b is NULL, no operation is performed.</p> <h3>struct rte_reorder_buffer * rte_reorder_create (const char * name, unsigned int socket_id, unsigned int size)</h3>
<p>Create a new reorder buffer instance</p>

<p>Allocate memory and initialize a new reorder buffer in that memory, returning the reorder buffer pointer to the user</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name to be given to the reorder buffer instance.
<br/>
<i>socket_id</i> The NUMA node on which the memory for the reorder buffer instance is to be reserved.
<br/>
<i>size</i> Max number of elements that can be stored in the reorder buffer</p>
<p><b>Returns</b></p>
<p>The initialized reorder buffer instance, or NULL on error On error case, rte_errno will be set appropriately:</p><ul> <li>ENOMEM - no appropriate memory area found in which to create memzone</li> <li>EINVAL - invalid parameters</li>
</ul> <h3>struct rte_reorder_buffer struct rte_reorder_buffer * rte_reorder_init (struct rte_reorder_buffer * b, unsigned int bufsize, const char * name, unsigned int size)</h3>
<p>Initializes given reorder buffer instance</p>

<p><b>Parameters</b></p>
<p><i>b</i> Reorder buffer instance to initialize
<br/>
<i>bufsize</i> Size of the reorder buffer
<br/>
<i>name</i> The name to be given to the reorder buffer
<br/>
<i>size</i> Number of elements that can be stored in reorder buffer</p>
<p><b>Returns</b></p>
<p>The initialized reorder buffer instance, or NULL on error On error case, rte_errno will be set appropriately:</p><ul> <li>EINVAL - invalid parameters</li> <li>ENOMEM - not enough memory to register dynamic field</li>
</ul> <h3>struct rte_reorder_buffer * rte_reorder_find_existing (const char * name)</h3>
<p>Find an existing reorder buffer instance and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the reorder buffer instance as passed to <b>rte_reorder_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to reorder buffer instance or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return. reorder instance list</dd>
</dl> <h3>void rte_reorder_reset (struct rte_reorder_buffer * b)</h3>
<p>Reset the given reorder buffer instance with initial values.</p>

<p><b>Parameters</b></p>
<p><i>b</i> Reorder buffer instance which has to be reset</p> <h3>int rte_reorder_insert (struct rte_reorder_buffer * b, struct <b>rte_mbuf</b> * mbuf)</h3>
<p>Insert given mbuf in reorder buffer in its correct position</p>

<p>The given mbuf is to be reordered relative to other mbufs in the system. The mbuf must contain a sequence number which is then used to place the buffer in the correct position in the reorder buffer. Reordered packets can later be taken from the buffer using the <b>rte_reorder_drain()</b> API.</p>

<p><b>Parameters</b></p>
<p><i>b</i> Reorder buffer where the mbuf has to be inserted.
<br/>
<i>mbuf</i> mbuf of packet that needs to be inserted in reorder buffer.</p>
<p><b>Returns</b></p>
<p>0 on success -1 on error On error case, rte_errno will be set appropriately:</p><ul> <li>ENOSPC - Cannot move existing mbufs from reorder buffer to accommodate early mbuf, but it can be accommodated by performing drain and then insert.</li> <li>ERANGE - Too early or late mbuf which is vastly out of range of expected window should be ignored without any handling.</li>
</ul> <h3>unsigned int rte_reorder_drain (struct rte_reorder_buffer * b, struct <b>rte_mbuf</b> ** mbufs, unsigned max_mbufs)</h3>
<p>Fetch reordered buffers</p>

<p>Returns a set of in-order buffers from the reorder buffer structure. Gaps may be present in the sequence numbers of the mbuf if packets have been delayed too long before reaching the reorder window, or have been previously dropped by the system.</p>

<p><b>Parameters</b></p>
<p><i>b</i> Reorder buffer instance from which packets are to be drained
<br/>
<i>mbufs</i> array of mbufs where reordered packets will be inserted from reorder buffer
<br/>
<i>max_mbufs</i> the number of elements in the mbufs array.</p>
<p><b>Returns</b></p>
<p>number of mbuf pointers written to mbufs. 0 &lt;= N &lt; max_mbufs.</p> <h3>__rte_experimental unsigned int rte_reorder_drain_up_to_seqn (struct rte_reorder_buffer * b, struct <b>rte_mbuf</b> ** mbufs, unsigned int max_mbufs, rte_reorder_seqn_t seqn)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Fetch set of reordered packets up to specified sequence number (exclusive).</p>

<p>Returns a set of in-order packets from the reorder buffer structure. Gaps may be present since reorder buffer will try to fetch all possible packets up to given sequence number.</p>

<p><b>Parameters</b></p>
<p><i>b</i> Reorder buffer instance from which packets are to be drained.
<br/>
<i>mbufs</i> Array of mbufs where reordered packets will be inserted from reorder buffer.
<br/>
<i>max_mbufs</i> The number of elements in the mbuf array.
<br/>
<i>seqn</i> Sequence number up to which buffer will be drained.</p>
<p><b>Returns</b></p>
<p>Number of mbuf pointers written to mbufs. 0 &lt;= N &lt; max_mbufs.</p> <h3>__rte_experimental unsigned int rte_reorder_min_seqn_set (struct rte_reorder_buffer * b, rte_reorder_seqn_t min_seqn)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Set minimum sequence number of packet allowed to be buffered. To successfully set new value, reorder buffer has to be empty (after create, reset or drain_all).</p>

<p><b>Parameters</b></p>
<p><i>b</i> Empty reorder buffer instance to modify.
<br/>
<i>min_seqn</i> New sequence number to set.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative value otherwise.</p> <h3>__rte_experimental unsigned int rte_reorder_memory_footprint_get (unsigned int size)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Determine the amount of memory needed by the reorder buffer to accommodate a given number of elements.</p>
<p><b>See also</b></p>
<p><b>rte_reorder_init()</b></p>
<p><b>Parameters</b></p>
<p><i>size</i> Number of elements that can be stored in reorder buffer.</p>
<p><b>Returns</b></p>
<p>Reorder buffer footprint measured in bytes.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
