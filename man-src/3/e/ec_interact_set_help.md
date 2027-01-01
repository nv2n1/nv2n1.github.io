---
title: "ec_interact_set_help(3)"
name: "ec_interact_set_help"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_set_help/"
description: "ec_interact_set_help – Set help on a grammar node."
---

<p>ec_interact_set_help – Set help on a grammar node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
int ec_interact_set_help(
    struct ec_node   *node,  /* The ec_node on which to add the help attribute. */
    const char       *help   /* The help string. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Set the node attribute <i>EC_INTERACT_HELP_ATTR</i> on the node, containing the given string. It is used by the ec_interact functions to display contextual helps on completion or parsing error.</p> <h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_interact_get_completions</i>(3), <i>ec_interact_print_helps</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_print_cols</i>(3), <i>ec_interact_append_chars</i>(3), <i>ec_interact_set_desc</i>(3), <i>ec_interact_get_callback</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_get_error_helps</i>(3), <i>ec_interact_free_completions</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
