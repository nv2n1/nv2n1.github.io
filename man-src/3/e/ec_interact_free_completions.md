---
title: "ec_interact_free_completions(3)"
name: "ec_interact_free_completions"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_free_completions/"
description: "ec_interact_free_completions – Free the array of completion matches."
---

<p>ec_interact_free_completions – Free the array of completion matches.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
void ec_interact_free_completions(
    char   **matches,  /* The array of matches. */
    size_t   n         /* The size of the array. */
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_interact_get_completions</i>(3), <i>ec_interact_print_helps</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_print_cols</i>(3), <i>ec_interact_set_help</i>(3), <i>ec_interact_append_chars</i>(3), <i>ec_interact_set_desc</i>(3), <i>ec_interact_get_callback</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_get_error_helps</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
