---
title: "ec_node_option_set_child(3)"
name: "ec_node_option_set_child"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_option_set_child/"
description: "ec_node_option_set_child – Set the child of an option node."
---

<p>ec_node_option_set_child – Set the child of an option node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_option.h&gt;
int ec_node_option_set_child(
    struct ec_node   *gen_node,  /* The option node. */
    /*
     * The child node. It is consumed and will be freed when the parent is
     * freed, or immediately on error.
     */
    struct ec_node   *child
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_option</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
