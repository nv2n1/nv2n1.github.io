---
title: "ec_interact_print_cols(3)"
name: "ec_interact_print_cols"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_print_cols/"
description: "ec_interact_print_cols – Print completion matches as columns."
---

<p>ec_interact_print_cols – Print completion matches as columns.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
int ec_interact_print_cols(
    FILE                *out,      /* The pointer to the output stream. */
    unsigned int         width,    /* The number of columns on terminal. */
    char const *const   *matches,  /* The string array of matches to display. */
    size_t               n         /* The size of the array. */
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_interact_get_completions</i>(3), <i>ec_interact_print_helps</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_set_help</i>(3), <i>ec_interact_append_chars</i>(3), <i>ec_interact_set_desc</i>(3), <i>ec_interact_get_callback</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_get_error_helps</i>(3), <i>ec_interact_free_completions</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
