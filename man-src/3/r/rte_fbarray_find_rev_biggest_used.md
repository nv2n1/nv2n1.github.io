---
title: "rte_fbarray_find_rev_biggest_used(3)"
name: "rte_fbarray_find_rev_biggest_used"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fbarray_find_rev_biggest_used/"
description: "rte_fbarray.h"
---

<p>rte_fbarray.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;rte_rwlock.h&gt;</code></pre><h3>Functions</h3><pre><code>int rte_fbarray_init (struct rte_fbarray *arr, const char *name, unsigned int len, unsigned int elt_sz)
int rte_fbarray_attach (struct rte_fbarray *arr)
int rte_fbarray_destroy (struct rte_fbarray *arr)
int rte_fbarray_detach (struct rte_fbarray *arr)
void * rte_fbarray_get (const struct rte_fbarray *arr, unsigned int idx)
int rte_fbarray_find_idx (const struct rte_fbarray *arr, const void *elt)
int rte_fbarray_set_used (struct rte_fbarray *arr, unsigned int idx)
int rte_fbarray_set_free (struct rte_fbarray *arr, unsigned int idx)
int rte_fbarray_is_used (struct rte_fbarray *arr, unsigned int idx)
int rte_fbarray_find_next_free (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_next_used (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_next_n_free (struct rte_fbarray *arr, unsigned int start, unsigned int n)
int rte_fbarray_find_next_n_used (struct rte_fbarray *arr, unsigned int start, unsigned int n)
int rte_fbarray_find_contig_free (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_contig_used (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_prev_free (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_prev_used (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_prev_n_free (struct rte_fbarray *arr, unsigned int start, unsigned int n)
int rte_fbarray_find_prev_n_used (struct rte_fbarray *arr, unsigned int start, unsigned int n)
int rte_fbarray_find_rev_contig_free (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_rev_contig_used (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_biggest_free (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_biggest_used (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_rev_biggest_free (struct rte_fbarray *arr, unsigned int start)
int rte_fbarray_find_rev_biggest_used (struct rte_fbarray *arr, unsigned int start)
void rte_fbarray_dump_metadata (struct rte_fbarray *arr, FILE *f)</code></pre><h2>Detailed Description</h2>
<p>File-backed shared indexed array for DPDK.</p>

<p>Basic workflow is expected to be the following: 1) Allocate array either using <b>rte_fbarray_init()</b><b> or </b><b>rte_fbarray_attach()</b><b> (depending on whether it's shared between multiple DPDK processes) 2) find free spots using </b><b>rte_fbarray_find_next_free()</b><b> 3) get pointer to data in the free spot using </b><b>rte_fbarray_get()</b><b>, and copy data into the pointer (element size is fixed) 4) mark entry as used using </b><b>rte_fbarray_set_used()</b><b></b></p>

<p>Calls to <b>rte_fbarray_init()</b><b> and </b><b>rte_fbarray_destroy()</b><b> will have consequences for all processes, while calls to </b><b>rte_fbarray_attach()</b><b> and </b><b>rte_fbarray_detach()</b><b> will only have consequences within a single process. Therefore, it is safe to call </b><b>rte_fbarray_attach()</b><b> or </b><b>rte_fbarray_detach()</b><b> while another process is using </b>rte_fbarray<b>, provided no other thread within the same process will try to use </b>rte_fbarray<b> before attaching or after detaching. It is not safe to call </b><b>rte_fbarray_init()</b><b> or </b><b>rte_fbarray_destroy()</b><b> while another thread or another process is using </b>rte_fbarray<b>.</b></p>
<p>Definition in file <b>rte_fbarray.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_fbarray_init (struct rte_fbarray * arr, const char * name, unsigned int len, unsigned int elt_sz)</h3>
<p>Set up rte_fbarray structure and allocate underlying resources.</p>

<p>Call this function to correctly set up rte_fbarray and allocate underlying files that will be backing the data in the current process. Note that in order to use and share rte_fbarray between multiple processes, data pointed to by arr pointer must itself be allocated in shared memory.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated rte_fbarray structure.
<br/>
<i>name</i> Unique name to be assigned to this array.
<br/>
<i>len</i> Number of elements initially available in the array.
<br/>
<i>elt_sz</i> Size of each element.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_attach (struct rte_fbarray * arr)</h3>
<p>Attach to a file backing an already allocated and correctly set up rte_fbarray structure.</p>

<p>Call this function to attach to file that will be backing the data in the current process. The structure must have been previously correctly set up with a call to <b>rte_fbarray_init()</b><b>. Calls to </b><b>rte_fbarray_attach()</b><b> are usually meant to be performed in a multiprocessing scenario, with data pointed to by </b>arr<b> pointer allocated in shared memory.</b></p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_destroy (struct rte_fbarray * arr)</h3>
<p>Deallocate resources for an already allocated and correctly set up rte_fbarray structure, and remove the underlying file.</p>

<p>Call this function to deallocate all resources associated with an rte_fbarray structure within the current process. This will also zero-fill data pointed to by arr pointer and remove the underlying file backing the data, so it is expected that by the time this function is called, all other processes have detached from this rte_fbarray.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_detach (struct rte_fbarray * arr)</h3>
<p>Deallocate resources for an already allocated and correctly set up rte_fbarray structure.</p>

<p>Call this function to deallocate all resources associated with an rte_fbarray structure within current process.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>void * rte_fbarray_get (const struct rte_fbarray * arr, unsigned int idx)</h3>
<p>Get pointer to element residing at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>idx</i> Index of an element to get a pointer to.</p>
<p><b>Returns</b></p> <ul> <li>non-NULL pointer on success.</li> <li>NULL on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_idx (const struct rte_fbarray * arr, const void * elt)</h3>
<p>Find index of a specified element within the array.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>elt</i> Pointer to element to find index to.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_set_used (struct rte_fbarray * arr, unsigned int idx)</h3>
<p>Mark specified element as used.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>idx</i> Element index to mark as used.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_set_free (struct rte_fbarray * arr, unsigned int idx)</h3>
<p>Mark specified element as free.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>idx</i> Element index to mark as free.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_is_used (struct rte_fbarray * arr, unsigned int idx)</h3>
<p>Check whether element at specified index is marked as used.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>idx</i> Element index to check as used.</p>
<p><b>Returns</b></p> <ul> <li>1 if element is used.</li> <li>0 if element is unused.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_next_free (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find index of next free element, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_next_used (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find index of next used element, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_next_n_free (struct rte_fbarray * arr, unsigned int start, unsigned int n)</h3>
<p>Find index of next chunk of n free elements, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.
<br/>
<i>n</i> Number of free elements to look for.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_next_n_used (struct rte_fbarray * arr, unsigned int start, unsigned int n)</h3>
<p>Find index of next chunk of n used elements, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.
<br/>
<i>n</i> Number of used elements to look for.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_contig_free (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find how many more free entries there are, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_contig_used (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find how many more used entries there are, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_prev_free (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find index of previous free element, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_prev_used (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find index of previous used element, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_prev_n_free (struct rte_fbarray * arr, unsigned int start, unsigned int n)</h3>
<p>Find lowest start index of chunk of n free elements, down from specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.
<br/>
<i>n</i> Number of free elements to look for.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_prev_n_used (struct rte_fbarray * arr, unsigned int start, unsigned int n)</h3>
<p>Find lowest start index of chunk of n used elements, down from specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.
<br/>
<i>n</i> Number of used elements to look for.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_rev_contig_free (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find how many more free entries there are before specified index (like <b>rte_fbarray_find_contig_free</b><b> but going in reverse).</b></p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_rev_contig_used (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find how many more used entries there are before specified index (like <b>rte_fbarray_find_contig_used</b><b> but going in reverse).</b></p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_biggest_free (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find index of biggest chunk of free elements, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_biggest_used (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find index of biggest chunk of used elements, starting at specified index.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_rev_biggest_free (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find index of biggest chunk of free elements before a specified index (like <b>rte_fbarray_find_biggest_free</b><b>, but going in reverse).</b></p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>int rte_fbarray_find_rev_biggest_used (struct rte_fbarray * arr, unsigned int start)</h3>
<p>Find index of biggest chunk of used elements before a specified index (like <b>rte_fbarray_find_biggest_used</b><b>, but going in reverse).</b></p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>start</i> Element index to start search from.</p>
<p><b>Returns</b></p> <ul> <li>non-negative integer on success.</li> <li>-1 on failure, with <b>rte_errno</b><b> indicating reason for failure.</b></li>
</ul> <h3>void rte_fbarray_dump_metadata (struct rte_fbarray * arr, FILE * f)</h3>
<p>Dump rte_fbarray metadata.</p>

<p><b>Parameters</b></p>
<p><i>arr</i> Valid pointer to allocated and correctly set up rte_fbarray structure.
<br/>
<i>f</i> File object to dump information into.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
