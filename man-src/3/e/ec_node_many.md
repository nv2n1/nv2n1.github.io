---
title: "ec_node_many(3)"
name: "ec_node_many"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_many/"
description: "ec_node_many – Create a many node that matches its child multiple times."
---

<p>ec_node_many – Create a many node that matches its child multiple times.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_many.h&gt;
struct ec_node * ec_node_many(
    const char       *id,     /* The node identifier. */
    /*
     * The child node. It is consumed and will be freed when the parent is
     * freed, or immediately on error.
     */
    struct ec_node   *child,
    /*
     * Minimum number of repetitions. Use 0 for no minimum.
     */
    unsigned int      min,
    /*
     * Maximum number of repetitions. Use 0 for no maximum.
     */
    unsigned int      max
);</code></pre><h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_many_set_params</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
