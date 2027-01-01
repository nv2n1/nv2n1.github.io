---
title: "ec_node_option(3)"
name: "ec_node_option"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_option/"
description: "ec_node_option – Create an option node that makes its child optional."
---

<p>ec_node_option – Create an option node that makes its child optional.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_option.h&gt;
struct ec_node * ec_node_option(
    const char       *id,    /* The node identifier. */
    /*
     * The child node. It is consumed and will be freed when the parent is
     * freed, or immediately on error.
     */
    struct ec_node   *node
);</code></pre><h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_option_set_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
