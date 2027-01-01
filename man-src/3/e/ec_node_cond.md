---
title: "ec_node_cond(3)"
name: "ec_node_cond"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_cond/"
description: "ec_node_cond – Create a condition node."
---

<p>ec_node_cond – Create a condition node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_cond.h&gt;
struct ec_node * ec_node_cond(
    const char       *id,        /* The node identifier. */
    /*
     * The condition string. This is a function-based expression.
     */
    const char       *cond_str,
    struct ec_node   *child      /* The ecoli child node. */
);</code></pre><h2>DESCRIPTION</h2>
<p>The condition node checks that an expression is true before parsing/completing the child node. If it is false, the node doesn't match anything.</p> <h2>RETURN VALUE</h2>
<p>The new ecoli cond node.</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
