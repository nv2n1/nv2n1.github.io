---
title: "mtree_diff_subtree(3)"
name: "mtree_diff_subtree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtree_diff_subtree/"
description: "mtree_diff_subtree – compare two subtrees and return bitmap"
---

<p>mtree_diff_subtree – compare two subtrees and return bitmap</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mtree.h&gt;
unsigned char *mtree_diff_subtree(mtree_t *t1, mtree_t *t2, size_t root, unsigned bits);
unsigned char *mtree_diff_map(mtree_t *t1, mtree_t *t2);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mtree_diff_subtree</b> function performs a bredth-first comparison of the merkle trees <i>t1</i> and <i>t2</i> and returns a pointer to a bitmap, setting <i>bits</i> bits for any chunks that differ. <i>bits</i> should be set to the number of packets required to to transport each chunk. When bits &gt; 1, chunks will be fragmented into multiple packets, and the bitmap will represent the packets required.</p>
<p>Checking the popcount (Hamming Weight) of the returned bitmap gives the number of packets required to patch the differences.</p>
<p>The returned bitmap must be freed by the caller when no longer needed by passing to <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>
<p><b>mtree_diff_map</b>() is a convenience wrapper that is the same as calling <b>mtree_diff_subtree</b>() with <i>root</i> set to zero (whole tree) and <i>bits</i> set to one. Thus, it returns a bitmap of the entire tree with a single bit per chunk.</p> <h2>RETURN VALUE</h2>
<p><b>mtree_verify</b>() returns zero if the tree is valid, or NULL on error, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough space/cannot allocate memory (POSIX.1-2001).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mtree_init</b>(3), <b>mtree_free</b>(3), <b>mtree_build</b>(3), <b><a href="/docs/linux/man/3-free/">free</a></b>(3)</p>
