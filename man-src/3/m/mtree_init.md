---
title: "mtree_init(3)"
name: "mtree_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtree_init/"
description: "mtree_init, mtree_free – initialize and free a merkle tree"
---

<p>mtree_init, mtree_free – initialize and free a merkle tree</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mtree.h&gt;
int mtree_init(mtree_t *tree, size_t sz);
void mtree_free(mtree_t *tree);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>tree_init</b> function initializes the merkle tree structure <i>tree</i> with base data size <i>sz</i>. sz is the size in bytes of the base file or data which will be used to build the tree by calling <b>mtree_build</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>mtree_init</b>() returns zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>The <b>mtree_free</b>() function returns no value, and preserves <i>errno</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough space/cannot allocate memory (POSIX.1-2001).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mdex_get</b>(3), <b>mdex_put</b>(3), <b>mdex_del</b>(3)</p>
