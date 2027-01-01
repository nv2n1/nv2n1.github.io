---
title: "ec_node_subset_min(3)"
name: "ec_node_subset_min"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_subset_min/"
description: "ec_node_subset_min – Create an empty subset node with a minimum number of children that must match."
---

<p>ec_node_subset_min – Create an empty subset node with a minimum number of children that must match.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_subset.h&gt;
struct ec_node * ec_node_subset_min(
    const char   *id,   /* The node identifier. */
    unsigned int  min   /* The minimum number of children that must match. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Use <i>ec_node_subset_add()</i> to add children.</p> <h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_subset</i>(3), <i>ec_node_subset_set_min</i>(3), <i>ec_node_subset_get_min</i>(3), <i>ec_node_subset_add</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
