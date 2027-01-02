---
title: "rte_rcu_qsbr_thread_unregister(3)"
name: "rte_rcu_qsbr_thread_unregister"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rcu_qsbr_thread_unregister/"
description: "rte_rcu_qsbr.h"
---

<p>rte_rcu_qsbr.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;inttypes.h&gt;
#include &lt;stdalign.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_atomic.h&gt;
#include &lt;rte_ring.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_rcu_qsbr_dq_parameters</p><h3>Macros</h3><pre><code>#define RTE_RCU_QSBR_DQ_MT_UNSAFE 1</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_rcu_qsbr_free_resource_t) (void *p, void *e, unsigned int n)</code></pre><h3>Functions</h3><pre><code>size_t rte_rcu_qsbr_get_memsize (uint32_t max_threads)
int rte_rcu_qsbr_init (struct rte_rcu_qsbr *v, uint32_t max_threads)
int rte_rcu_qsbr_thread_register (struct rte_rcu_qsbr *v, unsigned int thread_id)
int rte_rcu_qsbr_thread_unregister (struct rte_rcu_qsbr *v, unsigned int thread_id)
static __rte_always_inline void rte_rcu_qsbr_thread_online (struct rte_rcu_qsbr *v, unsigned int thread_id)
static __rte_always_inline void rte_rcu_qsbr_thread_offline (struct rte_rcu_qsbr *v, unsigned int thread_id)
static __rte_always_inline void rte_rcu_qsbr_lock (__rte_unused struct rte_rcu_qsbr *v, __rte_unused unsigned int thread_id)
static __rte_always_inline void rte_rcu_qsbr_unlock (__rte_unused struct rte_rcu_qsbr *v, __rte_unused unsigned int thread_id)
static __rte_always_inline uint64_t rte_rcu_qsbr_start (struct rte_rcu_qsbr *v)
static __rte_always_inline void rte_rcu_qsbr_quiescent (struct rte_rcu_qsbr *v, unsigned int thread_id)
static __rte_always_inline int rte_rcu_qsbr_check (struct rte_rcu_qsbr *v, uint64_t t, bool wait)
void rte_rcu_qsbr_synchronize (struct rte_rcu_qsbr *v, unsigned int thread_id)
int rte_rcu_qsbr_dump (FILE *f, struct rte_rcu_qsbr *v)
struct rte_rcu_qsbr_dq * rte_rcu_qsbr_dq_create (const struct rte_rcu_qsbr_dq_parameters *params)
int rte_rcu_qsbr_dq_enqueue (struct rte_rcu_qsbr_dq *dq, void *e)
int rte_rcu_qsbr_dq_reclaim (struct rte_rcu_qsbr_dq *dq, unsigned int n, unsigned int *freed, unsigned int *pending, unsigned int *available)
int rte_rcu_qsbr_dq_delete (struct rte_rcu_qsbr_dq *dq)</code></pre><h2>Detailed Description</h2>
<p>RTE Quiescent State Based Reclamation (QSBR).</p>

<p>Quiescent State (QS) is any point in the thread execution where the thread does not hold a reference to a data structure in shared memory. While using lock-less data structures, the writer can safely free memory once all the reader threads have entered quiescent state.</p>

<p>This library provides the ability for the readers to report quiescent state and for the writers to identify when all the readers have entered quiescent state.</p>
<p>Definition in file <b>rte_rcu_qsbr.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_RCU_QSBR_DQ_MT_UNSAFE 1</h3>
<p>Various flags supported. &lt; Enqueue and reclaim operations are multi-thread safe by default. The call back functions registered to free the resources are assumed to be multi-thread safe. Set this flag if multi-thread safety is not required.</p>
<p>Definition at line <b>143</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_rcu_qsbr_free_resource_t) (void *p, void *e, unsigned int n)</h3>
<p>Call back function called to free the resources.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pointer provided while creating the defer queue
<br/>
<i>e</i> Pointer to the resource data stored on the defer queue
<br/>
<i>n</i> Number of resources to free. Currently, this is set to 1.</p>
<p><b>Returns</b></p>
<p>None</p>
<p>Definition at line <b>131</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h2>Function Documentation</h2> <h3>size_t rte_rcu_qsbr_get_memsize (uint32_t max_threads)</h3>
<p>Return the size of the memory occupied by a Quiescent State variable.</p>

<p><b>Parameters</b></p>
<p><i>max_threads</i> Maximum number of threads reporting quiescent state on this variable.</p>
<p><b>Returns</b></p>
<p>On success - size of memory in bytes required for this QS variable. On error - 1 with error code set in rte_errno. Possible rte_errno codes are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - max_threads is 0</dd>
</dl> <h3>int rte_rcu_qsbr_init (struct rte_rcu_qsbr * v, uint32_t max_threads)</h3>
<p>Initialize a Quiescent State (QS) variable.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>max_threads</i> Maximum number of threads reporting quiescent state on this variable. This should be the same value as passed to rte_rcu_qsbr_get_memsize.</p>
<p><b>Returns</b></p>
<p>On success - 0 On error - 1 with error code set in rte_errno. Possible rte_errno codes are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - max_threads is 0 or 'v' is NULL.</dd>
</dl> <h3>int rte_rcu_qsbr_thread_register (struct rte_rcu_qsbr * v, unsigned int thread_id)</h3>
<p>Register a reader thread to report its quiescent state on a QS variable.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe. Any reader thread that wants to report its quiescent state must call this API. This can be called during initialization or as part of the packet processing loop.</p>

<p>Note that rte_rcu_qsbr_thread_online must be called before the thread updates its quiescent state using rte_rcu_qsbr_quiescent.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>thread_id</i> Reader thread with this thread ID will report its quiescent state on the QS variable. thread_id is a value between 0 and (max_threads - 1). 'max_threads' is the parameter passed in 'rte_rcu_qsbr_init' API.</p> <h3>int rte_rcu_qsbr_thread_unregister (struct rte_rcu_qsbr * v, unsigned int thread_id)</h3>
<p>Remove a reader thread, from the list of threads reporting their quiescent state on a QS variable.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe. This API can be called from the reader threads during shutdown. Ongoing quiescent state queries will stop waiting for the status from this unregistered reader thread.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>thread_id</i> Reader thread with this thread ID will stop reporting its quiescent state on the QS variable.</p> <h3><b>__rte_always_inline</b> void rte_rcu_qsbr_thread_online (struct rte_rcu_qsbr * v, unsigned int thread_id) [static]</h3>
<p>Add a registered reader thread, to the list of threads reporting their quiescent state on a QS variable.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe.</p>

<p>Any registered reader thread that wants to report its quiescent state must call this API before calling rte_rcu_qsbr_quiescent. This can be called during initialization or as part of the packet processing loop.</p>

<p>The reader thread must call rte_rcu_qsbr_thread_offline API, before calling any functions that block, to ensure that rte_rcu_qsbr_check API does not wait indefinitely for the reader thread to update its QS.</p>

<p>The reader thread must call rte_rcu_thread_online API, after the blocking function call returns, to ensure that rte_rcu_qsbr_check API waits for the reader thread to update its quiescent state.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>thread_id</i> Reader thread with this thread ID will report its quiescent state on the QS variable.</p>
<p>Definition at line <b>296</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_rcu_qsbr_thread_offline (struct rte_rcu_qsbr * v, unsigned int thread_id) [static]</h3>
<p>Remove a registered reader thread from the list of threads reporting their quiescent state on a QS variable.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe.</p>

<p>This can be called during initialization or as part of the packet processing loop.</p>

<p>The reader thread must call rte_rcu_qsbr_thread_offline API, before calling any functions that block, to ensure that rte_rcu_qsbr_check API does not wait indefinitely for the reader thread to update its QS.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>thread_id</i> rte_rcu_qsbr_check API will not wait for the reader thread with this thread ID to report its quiescent state on the QS variable.</p>
<p>Definition at line <b>349</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_rcu_qsbr_lock (<b>__rte_unused</b> struct rte_rcu_qsbr * v, <b>__rte_unused</b> unsigned int thread_id) [static]</h3>
<p>Acquire a lock for accessing a shared data structure.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe.</p>

<p>This API is provided to aid debugging. This should be called before accessing a shared data structure.</p>

<p>When RTE_LIBRTE_RCU_DEBUG is enabled a lock counter is incremented. Similarly rte_rcu_qsbr_unlock will decrement the counter. When the rte_rcu_qsbr_check API will verify that this counter is 0.</p>

<p>When RTE_LIBRTE_RCU_DEBUG is disabled, this API will do nothing.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>thread_id</i> Reader thread id</p>
<p>Definition at line <b>386</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_rcu_qsbr_unlock (<b>__rte_unused</b> struct rte_rcu_qsbr * v, <b>__rte_unused</b> unsigned int thread_id) [static]</h3>
<p>Release a lock after accessing a shared data structure.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe.</p>

<p>This API is provided to aid debugging. This should be called after accessing a shared data structure.</p>

<p>When RTE_LIBRTE_RCU_DEBUG is enabled, rte_rcu_qsbr_unlock will decrement a lock counter. rte_rcu_qsbr_check API will verify that this counter is 0.</p>

<p>When RTE_LIBRTE_RCU_DEBUG is disabled, this API will do nothing.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>thread_id</i> Reader thread id</p>
<p>Definition at line <b>419</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3><b>__rte_always_inline</b> uint64_t rte_rcu_qsbr_start (struct rte_rcu_qsbr * v) [static]</h3>
<p>Ask the reader threads to report the quiescent state status.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe and can be called from worker threads.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>This is the token for this call of the API. This should be passed to rte_rcu_qsbr_check API.</dd>
</dl> <p>Definition at line <b>449</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_rcu_qsbr_quiescent (struct rte_rcu_qsbr * v, unsigned int thread_id) [static]</h3>
<p>Update quiescent state for a reader thread.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe. All the reader threads registered to report their quiescent state on the QS variable must call this API.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>thread_id</i> Update the quiescent state for the reader with this thread ID.</p>
<p>Definition at line <b>478</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3><b>__rte_always_inline</b> int rte_rcu_qsbr_check (struct rte_rcu_qsbr * v, uint64_t t, bool wait) [static]</h3>
<p>Checks if all the reader threads have entered the quiescent state referenced by token.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe and can be called from the worker threads as well.</p>

<p>If this API is called with 'wait' set to true, the following factors must be considered:</p>

<p>1) If the calling thread is also reporting the status on the same QS variable, it must update the quiescent state status, before calling this API.</p>

<p>2) In addition, while calling from multiple threads, only one of those threads can be reporting the quiescent state status on a given QS variable.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>t</i> Token returned by rte_rcu_qsbr_start API
<br/>
<i>wait</i> If true, block till all the reader threads have completed entering the quiescent state referenced by token 't'.</p>
<p><b>Returns</b></p> <ul> <li>0 if all reader threads have NOT passed through specified number of quiescent states.</li> <li>1 if all reader threads have passed through specified number of quiescent states.</li>
</ul> <p>Definition at line <b>665</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3>void rte_rcu_qsbr_synchronize (struct rte_rcu_qsbr * v, unsigned int thread_id)</h3>
<p>Wait till the reader threads have entered quiescent state.</p>

<p>This is implemented as a lock-free function. It is multi-thread safe. This API can be thought of as a wrapper around rte_rcu_qsbr_start and rte_rcu_qsbr_check APIs.</p>

<p>If this API is called from multiple threads, only one of those threads can be reporting the quiescent state status on a given QS variable.</p>

<p><b>Parameters</b></p>
<p><i>v</i> QS variable
<br/>
<i>thread_id</i> Thread ID of the caller if it is registered to report quiescent state on this QS variable (i.e. the calling thread is also part of the readside critical section). If not, pass RTE_QSBR_THRID_INVALID.</p> <h3>int rte_rcu_qsbr_dump (FILE * f, struct rte_rcu_qsbr * v)</h3>
<p>Dump the details of a single QS variables to a file.</p>

<p>It is NOT multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output
<br/>
<i>v</i> QS variable</p>
<p><b>Returns</b></p>
<p>On success - 0 On error - 1 with error code set in rte_errno. Possible rte_errno codes are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - NULL parameters are passed</dd>
</dl> <h3>struct rte_rcu_qsbr_dq * rte_rcu_qsbr_dq_create (const struct <b>rte_rcu_qsbr_dq_parameters</b> * params)</h3>
<p>Create a queue used to store the data structure elements that can be freed later. This queue is referred to as 'defer queue'.</p>

<p><b>Parameters</b></p>
<p><i>params</i> Parameters to create a defer queue.</p>
<p><b>Returns</b></p>
<p>On success - Valid pointer to defer queue On error - NULL Possible rte_errno codes are:</p><ul> <li>EINVAL - NULL parameters are passed</li> <li>ENOMEM - Not enough memory</li>
</ul> <h3>int rte_rcu_qsbr_dq_enqueue (struct rte_rcu_qsbr_dq * dq, void * e)</h3>
<p>Enqueue one resource to the defer queue and start the grace period. The resource will be freed later after at least one grace period is over.</p>

<p>If the defer queue is full, it will attempt to reclaim resources. It will also reclaim resources at regular intervals to avoid the defer queue from growing too big.</p>

<p>Multi-thread safety is provided as the defer queue configuration. When multi-thread safety is requested, it is possible that the resources are not stored in their order of deletion. This results in resources being held in the defer queue longer than they should.</p>

<p><b>Parameters</b></p>
<p><i>dq</i> Defer queue to allocate an entry from.
<br/>
<i>e</i> Pointer to resource data to copy to the defer queue. The size of the data to copy is equal to the element size provided when the defer queue was created.</p>
<p><b>Returns</b></p>
<p>On success - 0 On error - 1 with rte_errno set to</p><ul> <li>EINVAL - NULL parameters are passed</li> <li>ENOSPC - Defer queue is full. This condition can not happen if the defer queue size is equal (or larger) than the number of elements in the data structure.</li>
</ul> <h3>int rte_rcu_qsbr_dq_reclaim (struct rte_rcu_qsbr_dq * dq, unsigned int n, unsigned int * freed, unsigned int * pending, unsigned int * available)</h3>
<p>Free resources from the defer queue.</p>

<p>This API is multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>dq</i> Defer queue to free an entry from.
<br/>
<i>n</i> Maximum number of resources to free.
<br/>
<i>freed</i> Number of resources that were freed.
<br/>
<i>pending</i> Number of resources pending on the defer queue. This number might not be accurate if multi-thread safety is configured.
<br/>
<i>available</i> Number of resources that can be added to the defer queue. This number might not be accurate if multi-thread safety is configured.</p>
<p><b>Returns</b></p>
<p>On successful reclamation of at least 1 resource - 0 On error - 1 with rte_errno set to</p><dl> 
<dt>•</dt> 
<dd>EINVAL - NULL parameters are passed</dd>
</dl> <h3>int rte_rcu_qsbr_dq_delete (struct rte_rcu_qsbr_dq * dq)</h3>
<p>Delete a defer queue.</p>

<p>It tries to reclaim all the resources on the defer queue. If any of the resources have not completed the grace period the reclamation stops and returns immediately. The rest of the resources are not reclaimed and the defer queue is not freed.</p>

<p><b>Parameters</b></p>
<p><i>dq</i> Defer queue to delete.</p>
<p><b>Returns</b></p>
<p>On success - 0 On error - 1 Possible rte_errno codes are:</p><dl> 
<dt>•</dt> 
<dd>EAGAIN - Some of the resources have not completed at least 1 grace period, try again.</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
