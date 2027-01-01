---
title: "ec_node_subset_add(3)"
name: "ec_node_subset_add"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_subset_add/"
description: "ec_node_subset_add – Add a child to a subset node."
---

<p>ec_node_subset_add – Add a child to a subset node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_subset.h&gt;
int ec_node_subset_add(
    struct ec_node   *node,   /* The subset node. */
    /*
     * The child node to add. It is consumed and will be freed when the parent
     * is freed, or immediately on error.
     */
    struct ec_node   *child
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_subset</i>(3), <i>ec_node_subset_set_min</i>(3), <i>ec_node_subset_min</i>(3), <i>ec_node_subset_get_min</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
