---
title: "ec_interact_get_error_helps(3)"
name: "ec_interact_get_error_helps"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_get_error_helps/"
description: "ec_interact_get_error_helps – Get suggestions after a parsing error for the current line."
---

<p>ec_interact_get_error_helps – Get suggestions after a parsing error for the current line.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
ssize_t ec_interact_get_error_helps(
    const struct ec_node       *node,       /* The pointer to the sh_lex grammar node. */
    const char                 *line,       /* The line from which to get error help. */
    /*
     * The pointer where the helps array will be returned.
     */
    struct ec_interact_help   **helps_out,
    /*
     * A pointer to an integer where the index of the error in the line string
     * is returned.
     */
    size_t                     *char_idx
);</code></pre><h2>STRUCTURES</h2>
<pre>A structure describing a contextual help.
<b></b>
<b>struct ec_interact_help {</b>
<b></b>
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>The size of the array on success (&gt;= 0), or -1 on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_interact_get_completions</i>(3), <i>ec_interact_print_helps</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_print_cols</i>(3), <i>ec_interact_set_help</i>(3), <i>ec_interact_append_chars</i>(3), <i>ec_interact_set_desc</i>(3), <i>ec_interact_get_callback</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_free_completions</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
