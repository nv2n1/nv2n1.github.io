---
title: "mtree_verify(3)"
name: "mtree_verify"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtree_verify/"
description: "mtree_verify – validate a merkle tree"
---

<p>mtree_verify – validate a merkle tree</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mtree.h&gt;
int mtree_verify(mtree_t *tree);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mtree_verify</b> function re-hashes the nodes in <i>tree</i> from the base to the root, returning zero if the tree is valid.</p> <h2>RETURN VALUE</h2>
<p><b>mtree_verify</b>() returns zero if the tree is valid, -1 if not.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>mtree_init</b>(3), <b>mtree_free</b>(3), <b>q_init</b>(3), <b>q_pool_create</b>(3), <b>q_job_seek</b>(3)</p>
