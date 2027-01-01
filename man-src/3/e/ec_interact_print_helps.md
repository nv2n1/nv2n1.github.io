---
title: "ec_interact_print_helps(3)"
name: "ec_interact_print_helps"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_print_helps/"
description: "ec_interact_print_helps – Print helps generated with ec_interact_get_helps()."
---

<p>ec_interact_print_helps – Print helps generated with <i>ec_interact_get_helps()</i>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
int ec_interact_print_helps(
    FILE                            *out,    /* The pointer to the output stream. */
    unsigned int                     width,  /* The number of columns on terminal. */
    /*
     * The helps array returned by ec_interact_get_helps().
     */
    const struct ec_interact_help   *helps,
    /*
     * The array size returned by ec_interact_get_helps().
     */
    size_t                           n
);</code></pre><h2>STRUCTURES</h2>
<pre>A structure describing a contextual help.
<b></b>
<b>struct ec_interact_help {</b>
<b></b>
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_interact_get_completions</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_print_cols</i>(3), <i>ec_interact_set_help</i>(3), <i>ec_interact_append_chars</i>(3), <i>ec_interact_set_desc</i>(3), <i>ec_interact_get_callback</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_get_error_helps</i>(3), <i>ec_interact_free_completions</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
