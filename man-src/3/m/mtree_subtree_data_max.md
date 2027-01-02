---
title: "mtree_subtree_data_max(3)"
name: "mtree_subtree_data_max"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtree_subtree_data_max/"
description: "mtree_subtree_data_min, mtree_subtree_data_max – return minmax data nodes"
---

<p>mtree_subtree_data_min, mtree_subtree_data_max – return minmax data nodes</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mtree.h&gt;
size_t mtree_subtree_data_min(size_t base, size_t root);
size_t mtree_subtree_data_max(size_t base, size_t root);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mtree_subtree_data_min</b> and <b>mtree_subtree_data_max</b> functions return the node number of the minimum and maximum data nodes respectively for the subtree with root node <i>root</i> for a tree with <i>base</i> data nodes.</p>
<p>Nodes are numbered from 0 = root.</p> <h2>RETURN VALUE</h2>
<p>These functions return the number of the min or max data node as appropriate.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>mtree_init</b>(3), <b>mtree_free</b>(3), <b>mtree_build</b>(3), <b>mtree_child</b>(3), <b>mtree_parent</b>(3)</p>
