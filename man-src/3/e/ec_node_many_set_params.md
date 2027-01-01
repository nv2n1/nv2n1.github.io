---
title: "ec_node_many_set_params(3)"
name: "ec_node_many_set_params"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_many_set_params/"
description: "ec_node_many_set_params – Set the parameters of a many node."
---

<p>ec_node_many_set_params – Set the parameters of a many node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_many.h&gt;
int ec_node_many_set_params(
    struct ec_node   *gen_node,  /* The many node. */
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
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_many</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
