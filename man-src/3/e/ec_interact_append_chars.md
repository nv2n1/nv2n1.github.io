---
title: "ec_interact_append_chars(3)"
name: "ec_interact_append_chars"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_append_chars/"
description: "ec_interact_append_chars – Get characters to append to the line for a completion."
---

<p>ec_interact_append_chars – Get characters to append to the line for a completion.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
char * ec_interact_append_chars(
    /*
     * The completion object containing all the completion items.
     */
    const struct ec_comp   *cmpl
);</code></pre><h2>RETURN VALUE</h2>
<p>An allocated string to be appended to the current line (must be freed by the caller using free()). This string can be empty if there is no completion or if completions start with a different letter. Return NULL on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_interact_get_completions</i>(3), <i>ec_interact_print_helps</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_print_cols</i>(3), <i>ec_interact_set_help</i>(3), <i>ec_interact_set_desc</i>(3), <i>ec_interact_get_callback</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_get_error_helps</i>(3), <i>ec_interact_free_completions</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
