---
title: "ec_node_subset_set_min(3)"
name: "ec_node_subset_set_min"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_subset_set_min/"
description: "ec_node_subset_set_min – Set the minimum number of children that must match."
---

<p>ec_node_subset_set_min – Set the minimum number of children that must match.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_subset.h&gt;
int ec_node_subset_set_min(
    struct ec_node   *node,  /* The subset node. */
    unsigned int      min    /* The minimum number of children that must match. */
);</code></pre><h2>DESCRIPTION</h2>
<p>By default, a subset node accepts zero matching children. Use this function to require a minimum number of children to match for the parse to succeed.</p> <h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_subset</i>(3), <i>ec_node_subset_min</i>(3), <i>ec_node_subset_get_min</i>(3), <i>ec_node_subset_add</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
