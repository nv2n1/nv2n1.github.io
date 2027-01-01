---
title: "ec_interact_get_callback(3)"
name: "ec_interact_get_callback"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_get_callback/"
description: "ec_interact_get_callback – Get callback attached to a parse tree."
---

<p>ec_interact_get_callback – Get callback attached to a parse tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
ec_interact_command_cb_t ec_interact_get_callback(
    struct ec_pnode   *parse   /* The parsed tree. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This function browses the parse tree and try to find an attribute <i>EC_INTERACT_CB_ATTR</i> attached to a grammar node referenced in the tree. Return the value of this attribute, which is a function pointer.</p> <h2>RETURN VALUE</h2>
<p>The function pointer used as command callback.</p> <h2>SEE ALSO</h2>
<p><i>ec_interact_get_completions</i>(3), <i>ec_interact_print_helps</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_print_cols</i>(3), <i>ec_interact_set_help</i>(3), <i>ec_interact_append_chars</i>(3), <i>ec_interact_set_desc</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_get_error_helps</i>(3), <i>ec_interact_free_completions</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
