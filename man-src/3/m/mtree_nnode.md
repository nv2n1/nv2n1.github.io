---
title: "mtree_nnode(3)"
name: "mtree_nnode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtree_nnode/"
description: "mtree_nnode – return pointer to mtree node"
---

<p>mtree_nnode – return pointer to mtree node</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mtree.h&gt;
uint8_t *mtree_nnode(mtree_t *tree, size_t node);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mtree_nnode</b> function returns a pointer to the hash of node <i>node</i>, where 0 = root.</p> <h2>RETURN VALUE</h2>
<p><b>mtree_nnode</b>() returns a pointer to the hash of the numbered node. On error, NULL is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ERANGE</b></dt> 
<dd>The <i>node</i> requested is out of range for <i>tree</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mtree_init</b>(3), <b>mtree_free</b>(3), <b>mtree_build</b>(3)</p>
