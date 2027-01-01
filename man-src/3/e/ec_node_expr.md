---
title: "ec_node_expr(3)"
name: "ec_node_expr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_expr/"
description: "ec_node_expr – Create an expression node."
---

<p>ec_node_expr – Create an expression node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_expr.h&gt;
struct ec_node * ec_node_expr(
    const char   *id   /* The node identifier. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_expr_set_val_node</i>(3), <i>ec_node_expr_add_bin_op</i>(3), <i>ec_node_expr_add_pre_op</i>(3), <i>ec_node_expr_add_parenthesis</i>(3), <i>ec_node_expr_eval</i>(3), <i>ec_node_expr_add_post_op</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
