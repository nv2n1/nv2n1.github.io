---
title: "mdex_tree_hash(3)"
name: "mdex_tree_hash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdex_tree_hash/"
description: "mdex_tree_hash – create hash of merkle tree root"
---

<p>mdex_tree_hash – create hash of merkle tree root</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mdex.h&gt;
int mdex_tree_hash(unsigned char *hash, size_t hashlen, mtree_t *mtree, size_t n);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mdex_tree_hash</b> function creates a <i>hash</i> of length <i>hashlen</i> from the root node of <i>mtree</i> with key <i>n</i>. This is used to index an mtree in several parts, and to distinguish the root node from the first data node when nodes = 1.</p> <h2>RETURN VALUE</h2>
<p>The <b>mdex_tree_hash</b>() returns zero on success. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>hash_generic_key</b>(3), <b>mdex_init</b>(3), <b>mdex_free</b>(3), <b>mdex_get</b>(3), <b>mdex_put</b>(3), <b>mdex_del</b>(3), <b>lc_share</b>(3)</p>
