---
title: "rte_soring_enqueux_burst(3)"
name: "rte_soring_enqueux_burst"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_soring_enqueux_burst/"
description: "rte_soring.h"
---

<p>rte_soring.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ring.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_SORING_ST_BIT 30
#define RTE_SORING_ELEM_MAX (RTE_BIT32(RTE_SORING_ST_BIT) - 1)</code></pre><h3>Functions</h3><pre><code>__rte_experimental ssize_t rte_soring_get_memsize (const struct rte_soring_param *prm)
__rte_experimental int rte_soring_init (struct rte_soring *r, const struct rte_soring_param *prm)
__rte_experimental unsigned int rte_soring_count (const struct rte_soring *r)
__rte_experimental unsigned int rte_soring_free_count (const struct rte_soring *r)
__rte_experimental void rte_soring_dump (FILE *f, const struct rte_soring *r)
__rte_experimental uint32_t rte_soring_enqueue_bulk (struct rte_soring *r, const void *objs, uint32_t n, uint32_t *free_space)
__rte_experimental uint32_t rte_soring_enqueux_bulk (struct rte_soring *r, const void *objs, const void *meta, uint32_t n, uint32_t *free_space)
__rte_experimental uint32_t rte_soring_enqueue_burst (struct rte_soring *r, const void *objs, uint32_t n, uint32_t *free_space)
__rte_experimental uint32_t rte_soring_enqueux_burst (struct rte_soring *r, const void *objs, const void *meta, uint32_t n, uint32_t *free_space)
__rte_experimental uint32_t rte_soring_dequeue_bulk (struct rte_soring *r, void *objs, uint32_t num, uint32_t *available)
__rte_experimental uint32_t rte_soring_dequeux_bulk (struct rte_soring *r, void *objs, void *meta, uint32_t num, uint32_t *available)
__rte_experimental uint32_t rte_soring_dequeue_burst (struct rte_soring *r, void *objs, uint32_t num, uint32_t *available)
__rte_experimental uint32_t rte_soring_dequeux_burst (struct rte_soring *r, void *objs, void *meta, uint32_t num, uint32_t *available)
__rte_experimental uint32_t rte_soring_acquire_bulk (struct rte_soring *r, void *objs, uint32_t stage, uint32_t num, uint32_t *ftoken, uint32_t *available)
__rte_experimental uint32_t rte_soring_acquirx_bulk (struct rte_soring *r, void *objs, void *meta, uint32_t stage, uint32_t num, uint32_t *ftoken, uint32_t *available)
__rte_experimental uint32_t rte_soring_acquire_burst (struct rte_soring *r, void *objs, uint32_t stage, uint32_t num, uint32_t *ftoken, uint32_t *available)
__rte_experimental uint32_t rte_soring_acquirx_burst (struct rte_soring *r, void *objs, void *meta, uint32_t stage, uint32_t num, uint32_t *ftoken, uint32_t *available)
__rte_experimental void rte_soring_release (struct rte_soring *r, const void *objs, uint32_t stage, uint32_t n, uint32_t ftoken)
__rte_experimental void rte_soring_releasx (struct rte_soring *r, const void *objs, const void *meta, uint32_t stage, uint32_t n, uint32_t ftoken)</code></pre><h2>Detailed Description</h2>
<p>This file contains definition of DPDK soring (Staged Ordered Ring) public API. Brief description: enqueue/dequeue works the same as for conventional <b>rte_ring</b>: any <b>rte_ring</b> sync types can be used, etc. Plus there could be multiple 'stages'. For each stage there is an acquire (start) and release (finish) operation. after some elems are 'acquired' - user can safely assume having exclusive possession of these elems till 'release' for them is done. Note that right now user has to release exactly the same number of elems acquired before. After 'release', elems can be 'acquired' by next stage and/or dequeued (in case of last stage). Extra debugging might be enabled with RTE_SORING_DEBUG macro.</p>
<p>Definition in file <b>rte_soring.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SORING_ST_BIT 30</h3>
<p>upper 2 bits are used for status</p>
<p>Definition at line <b>33</b> of file <b>rte_soring.h</b>.</p> <h3>#define RTE_SORING_ELEM_MAX (<b>RTE_BIT32</b>(<b>RTE_SORING_ST_BIT</b>) - 1)</h3>
<p>max possible number of elements in the soring</p>
<p>Definition at line <b>36</b> of file <b>rte_soring.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental ssize_t rte_soring_get_memsize (const struct rte_soring_param * prm)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Calculate the memory size needed for a soring</p>

<p>This function returns the number of bytes needed for a soring, given the expected parameters for it. This value is the sum of the size of the internal metadata and the size of the memory needed by the actual soring elements and their metadata. The value is aligned to a cache line size.</p>

<p><b>Parameters</b></p>
<p><i>prm</i> Pointer to the structure that contains soring creation parameters.</p>
<p><b>Returns</b></p> <ul> <li>The memory size needed for the soring on success.</li> <li>-EINVAL if provided parameter values are invalid.</li>
</ul> <h3>__rte_experimental int rte_soring_init (struct rte_soring * r, const struct rte_soring_param * prm)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Initialize a soring structure.</p>

<p>Initialize a soring structure in memory pointed by &quot;r&quot;. The size of the memory area must be large enough to store the soring internal structures plus the objects and metadata tables. It is strongly advised to use <b>rte_soring_get_memsize()</b> to get the appropriate size.</p>

<p><b>Parameters</b></p>
<p><i>r</i> Pointer to the soring structure.
<br/>
<i>prm</i> Pointer to the structure that contains soring creation parameters.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0 on success, or a negative error code.</dd>
</dl> <h3>__rte_experimental unsigned int rte_soring_count (const struct rte_soring * r)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Return the total number of filled entries in a soring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.</p>
<p><b>Returns</b></p>
<p>The number of entries in the soring.</p> <h3>__rte_experimental unsigned int rte_soring_free_count (const struct rte_soring * r)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Return the total number of unfilled entries in a soring.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.</p>
<p><b>Returns</b></p>
<p>The number of free entries in the soring.</p> <h3>__rte_experimental void rte_soring_dump (FILE * f, const struct rte_soring * r)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dump the status of the soring</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output
<br/>
<i>r</i> Pointer to the soring structure.</p> <h3>__rte_experimental uint32_t rte_soring_enqueue_bulk (struct rte_soring * r, const void * objs, uint32_t n, uint32_t * free_space)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue several objects on the soring. Enqueues exactly requested number of objects or none.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to enqueue. Size of objects to enqueue must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the soring from the 'objs'.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the soring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects enqueued, either 0 or n.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_enqueux_bulk (struct rte_soring * r, const void * objs, const void * meta, uint32_t n, uint32_t * free_space)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue several objects plus metadata on the soring. Enqueues exactly requested number of objects or none.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to enqueue. Size of objects to enqueue must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>meta</i> A pointer to an array of metadata values for each object to enqueue. Note that if user not using object metadata values, then this parameter can be NULL. Size of elements in this array must be the same value as 'meta_size' parameter used while creating the soring. If user created the soring with 'meta_size' value equals zero, then 'meta' parameter should be NULL. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the soring from the 'objs'.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the soring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects enqueued, either 0 or n.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_enqueue_burst (struct rte_soring * r, const void * objs, uint32_t n, uint32_t * free_space)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue several objects on the soring. Enqueues up to requested number of objects.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to enqueue. Size of objects to enqueue must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the soring from the 'objs'.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the soring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects enqueued.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_enqueux_burst (struct rte_soring * r, const void * objs, const void * meta, uint32_t n, uint32_t * free_space)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue several objects plus metadata on the soring. Enqueues up to requested number of objects.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to enqueue. Size of objects to enqueue must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>meta</i> A pointer to an array of metadata values for each object to enqueue. Note that if user not using object metadata values, then this parameter can be NULL. Size of elements in this array must be the same value as 'meta_size' parameter used while creating the soring. If user created the soring with 'meta_size' value equals zero, then 'meta' parameter should be NULL. Otherwise the results are undefined.
<br/>
<i>n</i> The number of objects to add in the soring from the 'objs'.
<br/>
<i>free_space</i> if non-NULL, returns the amount of space in the soring after the enqueue operation has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects enqueued.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_dequeue_bulk (struct rte_soring * r, void * objs, uint32_t num, uint32_t * available)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dequeue several objects from the soring. Dequeues exactly requested number of objects or none.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to dequeue. Size of objects to enqueue must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>num</i> The number of objects to dequeue from the soring into the objs.
<br/>
<i>available</i> If non-NULL, returns the number of remaining soring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects dequeued, either 0 or 'num'.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_dequeux_bulk (struct rte_soring * r, void * objs, void * meta, uint32_t num, uint32_t * available)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dequeue several objects plus metadata from the soring. Dequeues exactly requested number of objects or none.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to dequeue. Size of objects to enqueue must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>meta</i> A pointer to array of metadata values for each object to dequeue. Note that if user not using object metadata values, then this parameter can be NULL. Size of elements in this array must be the same value as 'meta_size' parameter used while creating the soring. If user created the soring with 'meta_size' value equals zero, then 'meta' parameter should be NULL. Otherwise the results are undefined.
<br/>
<i>num</i> The number of objects to dequeue from the soring into the objs.
<br/>
<i>available</i> If non-NULL, returns the number of remaining soring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects dequeued, either 0 or 'num'.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_dequeue_burst (struct rte_soring * r, void * objs, uint32_t num, uint32_t * available)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dequeue several objects from the soring. Dequeues up to requested number of objects.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to dequeue. Size of objects to enqueue must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>num</i> The number of objects to dequeue from the soring into the objs.
<br/>
<i>available</i> If non-NULL, returns the number of remaining soring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects dequeued.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_dequeux_burst (struct rte_soring * r, void * objs, void * meta, uint32_t num, uint32_t * available)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dequeue several objects plus metadata from the soring. Dequeues up to requested number of objects.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to dequeue. Size of objects to enqueue must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>meta</i> A pointer to array of metadata values for each object to dequeue. Note that if user not using object metadata values, then this parameter can be NULL. Size of elements in this array must be the same value as 'meta_size' parameter used while creating the soring. If user created the soring with 'meta_size' value equals zero, then 'meta' parameter should be NULL. Otherwise the results are undefined.
<br/>
<i>num</i> The number of objects to dequeue from the soring into the objs.
<br/>
<i>available</i> If non-NULL, returns the number of remaining soring entries after the dequeue has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects dequeued.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_acquire_bulk (struct rte_soring * r, void * objs, uint32_t stage, uint32_t num, uint32_t * ftoken, uint32_t * available)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Acquire several objects from the soring for given stage. Acquires exactly requested number of objects or none.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to acquire. Size of objects must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>stage</i> Stage to acquire objects for.
<br/>
<i>num</i> The number of objects to acquire.
<br/>
<i>ftoken</i> Pointer to the opaque 'token' value used by release() op. User has to store this value somewhere, and later provide to the release().
<br/>
<i>available</i> If non-NULL, returns the number of remaining soring entries for given stage after the acquire has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects acquired, either 0 or 'num'.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_acquirx_bulk (struct rte_soring * r, void * objs, void * meta, uint32_t stage, uint32_t num, uint32_t * ftoken, uint32_t * available)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Acquire several objects plus metadata from the soring for given stage. Acquires exactly requested number of objects or none.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to acquire. Size of objects must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>meta</i> A pointer to an array of metadata values for each for each acquired object. Note that if user not using object metadata values, then this parameter can be NULL. Size of elements in this array must be the same value as 'meta_size' parameter used while creating the soring. If user created the soring with 'meta_size' value equals zero, then 'meta' parameter should be NULL. Otherwise the results are undefined.
<br/>
<i>stage</i> Stage to acquire objects for.
<br/>
<i>num</i> The number of objects to acquire.
<br/>
<i>ftoken</i> Pointer to the opaque 'token' value used by release() op. User has to store this value somewhere, and later provide to the release().
<br/>
<i>available</i> If non-NULL, returns the number of remaining soring entries for given stage after the acquire has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects acquired, either 0 or 'num'.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_acquire_burst (struct rte_soring * r, void * objs, uint32_t stage, uint32_t num, uint32_t * ftoken, uint32_t * available)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Acquire several objects from the soring for given stage. Acquires up to requested number of objects.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to acquire. Size of objects must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>stage</i> Stage to acquire objects for.
<br/>
<i>num</i> The number of objects to acquire.
<br/>
<i>ftoken</i> Pointer to the opaque 'token' value used by release() op. User has to store this value somewhere, and later provide to the release().
<br/>
<i>available</i> If non-NULL, returns the number of remaining soring entries for given stage after the acquire has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects acquired.</dd>
</dl> <h3>__rte_experimental uint32_t rte_soring_acquirx_burst (struct rte_soring * r, void * objs, void * meta, uint32_t stage, uint32_t num, uint32_t * ftoken, uint32_t * available)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Acquire several objects plus metadata from the soring for given stage. Acquires up to requested number of objects.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to acquire. Size of objects must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>meta</i> A pointer to an array of metadata values for each for each acquired object. Note that if user not using object metadata values, then this parameter can be NULL. Size of elements in this array must be the same value as 'meta_size' parameter used while creating the soring. If user created the soring with 'meta_size' value equals zero, then 'meta' parameter should be NULL. Otherwise the results are undefined.
<br/>
<i>stage</i> Stage to acquire objects for.
<br/>
<i>num</i> The number of objects to acquire.
<br/>
<i>ftoken</i> Pointer to the opaque 'token' value used by release() op. User has to store this value somewhere, and later provide to the release().
<br/>
<i>available</i> If non-NULL, returns the number of remaining soring entries for given stage after the acquire has finished.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Actual number of objects acquired.</dd>
</dl> <h3>__rte_experimental void rte_soring_release (struct rte_soring * r, const void * objs, uint32_t stage, uint32_t n, uint32_t ftoken)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Release several objects for given stage back to the soring. Note that it means these objects become available for next stage or dequeue.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to release. Note that unless user needs to overwrite soring objects this parameter can be NULL. Size of objects must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>stage</i> Current stage.
<br/>
<i>n</i> The number of objects to release. Has to be the same value as returned by acquire() op.
<br/>
<i>ftoken</i> Opaque 'token' value obtained from acquire() op.</p> <h3>__rte_experimental void rte_soring_releasx (struct rte_soring * r, const void * objs, const void * meta, uint32_t stage, uint32_t n, uint32_t ftoken)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Release several objects plus metadata for given stage back to the soring. Note that it means these objects become available for next stage or dequeue.</p>

<p><b>Parameters</b></p>
<p><i>r</i> A pointer to the soring structure.
<br/>
<i>objs</i> A pointer to an array of objects to release. Note that unless user needs to overwrite soring objects this parameter can be NULL. Size of objects must be the same value as 'elem_size' parameter used while creating the soring. Otherwise the results are undefined.
<br/>
<i>meta</i> A pointer to an array of metadata values for each object to release. Note that if user not using object metadata values, then this parameter can be NULL. Size of elements in this array must be the same value as 'meta_size' parameter used while creating the soring. If user created the soring with 'meta_size' value equals zero, then meta parameter should be NULL. Otherwise the results are undefined.
<br/>
<i>stage</i> Current stage.
<br/>
<i>n</i> The number of objects to release. Has to be the same value as returned by acquire() op.
<br/>
<i>ftoken</i> Opaque 'token' value obtained from acquire() op.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
