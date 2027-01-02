---
title: "mtree_child(3)"
name: "mtree_child"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtree_child/"
description: "mtree_child – return node number of first child node"
---

<p>mtree_child – return node number of first child node</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mtree.h&gt;
size_t mtree_child(mtree_t *tree, size_t node);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mtree_nnode</b> function returns the node number of the first child of <i>node</i> in <i>tree</i>.</p>
<p>Nodes are numbered from 0 = root.</p> <h2>RETURN VALUE</h2>
<p><b>mtree_child</b>() returns the number of the first child node, or 0 if none.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>mtree_init</b>(3), <b>mtree_free</b>(3), <b>mtree_build</b>(3)</p>
