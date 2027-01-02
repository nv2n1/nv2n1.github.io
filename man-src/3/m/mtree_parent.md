---
title: "mtree_parent(3)"
name: "mtree_parent"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtree_parent/"
description: "mtree_parent – return node number of parent node"
---

<p>mtree_parent – return node number of parent node</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mtree.h&gt;
size_t mtree_parent(size_t node);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mtree_nnode</b> function returns the node number of the parent of <i>node.</i></p>
<p>This calculation is independent of the tree, and is implemented as a macro.</p>
<p>Nodes are numbered from 0 = root.</p> <h2>RETURN VALUE</h2>
<p><b>mtree_parent</b>() returns the number of the parent node.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>mtree_init</b>(3), <b>mtree_free</b>(3), <b>mtree_build</b>(3), <b>mtree_child</b>(3)</p>
