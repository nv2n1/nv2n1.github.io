---
title: "ec_interact_set_desc(3)"
name: "ec_interact_set_desc"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_set_desc/"
description: "ec_interact_set_desc – Set short description of a grammar node."
---

<p>ec_interact_set_desc – Set short description of a grammar node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
int ec_interact_set_desc(
    struct ec_node   *node,  /* The ec_node on which to add the desc attribute. */
    const char       *desc   /* The short description string. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Set the node attribute <i>EC_INTERACT_DESC_ATTR</i> on the node, containing the given string. It is used by the ec_interact functions to display the short description of the contextual help, overriding the value provided by <i>ec_node_desc()</i>.</p> <h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_interact_get_completions</i>(3), <i>ec_interact_print_helps</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_print_cols</i>(3), <i>ec_interact_set_help</i>(3), <i>ec_interact_append_chars</i>(3), <i>ec_interact_get_callback</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_get_error_helps</i>(3), <i>ec_interact_free_completions</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
