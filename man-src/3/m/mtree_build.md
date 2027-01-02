---
title: "mtree_build(3)"
name: "mtree_build"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtree_build/"
description: "mtree_build – build a merkle tree from base data"
---

<p>mtree_build – build a merkle tree from base data</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mtree.h&gt;
int mtree_build(mtree_t *tree, void * const data, q_t *q);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mtree_build</b> function builds a merkle tree <i>tree</i> which was previously initialized with <b>mtree_init</b>(3) from the base data pointed to by <i>data</i>.</p>
<p>If <i>q</i> is not NULL, it must point to a queue <i>q_t</i> structure previously initialized with <b>q_init</b>(3). This queue will have jobs enqueued to build the tree. This is normally used in conjunction with a threadpool created with <b>q_pool_create</b>(3) with threads all calling <b>q_job_seek</b>(3).</p>
<p>If <i>q</i> is NULL, the creation and destruction of a queue and threadpool will be handled automatically.</p> <h2>RETURN VALUE</h2>
<p><b>mtree_init</b>() returns zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>The <b>mtree_free</b>() function returns no value, and preserves <i>errno</i>.</p> <h2>ERRORS</h2>
<p>TODO</p> <h2>BUGS</h2>
<p>No error handling.</p> <h2>EXAMPLE</h2>
<p>TODO</p> <h2>SEE ALSO</h2>
<p><b>mtree_init</b>(3), <b>mtree_free</b>(3), <b>q_init</b>(3), <b>q_pool_create</b>(3), <b>q_job_seek</b>(3)</p>
