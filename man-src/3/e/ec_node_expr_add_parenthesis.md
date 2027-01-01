---
title: "ec_node_expr_add_parenthesis(3)"
name: "ec_node_expr_add_parenthesis"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_expr_add_parenthesis/"
description: "ec_node_expr_add_parenthesis – Add parentheses to an expression node."
---

<p>ec_node_expr_add_parenthesis – Add parentheses to an expression node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_expr.h&gt;
int ec_node_expr_add_parenthesis(
    struct ec_node   *gen_node,  /* The expression node. */
    /*
     * The opening parenthesis node. It is consumed and will be freed when the
     * parent is freed, or immediately on error.
     */
    struct ec_node   *open,
    /*
     * The closing parenthesis node. It is consumed and will be freed when the
     * parent is freed, or immediately on error.
     */
    struct ec_node   *close
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_expr_set_val_node</i>(3), <i>ec_node_expr_add_bin_op</i>(3), <i>ec_node_expr</i>(3), <i>ec_node_expr_add_pre_op</i>(3), <i>ec_node_expr_eval</i>(3), <i>ec_node_expr_add_post_op</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
