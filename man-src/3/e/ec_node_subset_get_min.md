---
title: "ec_node_subset_get_min(3)"
name: "ec_node_subset_get_min"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_subset_get_min/"
description: "ec_node_subset_get_min – Get the minimum number of children that must match."
---

<p>ec_node_subset_get_min – Get the minimum number of children that must match.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_subset.h&gt;
unsigned int ec_node_subset_get_min(
    const struct ec_node   *node   /* The subset node. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The minimum number, or 0 if the node is not a subset.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_subset</i>(3), <i>ec_node_subset_set_min</i>(3), <i>ec_node_subset_min</i>(3), <i>ec_node_subset_add</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
