---
title: "ec_node_expr_eval(3)"
name: "ec_node_expr_eval"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_expr_eval/"
description: "ec_node_expr_eval – Evaluate a parsed expression."
---

<p>ec_node_expr_eval – Evaluate a parsed expression.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_expr.h&gt;
int ec_node_expr_eval(
    /*
     * On success, this pointer will be set to the evaluated result.
     */
    void                                **result,
    const struct ec_node                 *node,     /* The expression node. */
    struct ec_pnode                      *parse,    /* The parse tree to evaluate. */
    const struct ec_node_expr_eval_ops   *ops,      /* The evaluation callbacks. */
    void                                 *userctx   /* A user-defined context passed to all callbacks. */
);</code></pre><h2>STRUCTURES</h2>
<pre>Expression evaluation operations.
<b></b>
<b>struct ec_node_expr_eval_ops {</b>
<b></b>
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_expr_set_val_node</i>(3), <i>ec_node_expr_add_bin_op</i>(3), <i>ec_node_expr</i>(3), <i>ec_node_expr_add_pre_op</i>(3), <i>ec_node_expr_add_parenthesis</i>(3), <i>ec_node_expr_add_post_op</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
