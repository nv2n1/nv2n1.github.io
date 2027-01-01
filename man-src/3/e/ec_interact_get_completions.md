---
title: "ec_interact_get_completions(3)"
name: "ec_interact_get_completions"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_interact_get_completions/"
description: "ec_interact_get_completions – Get completion matches as an array of strings."
---

<p>ec_interact_get_completions – Get completion matches as an array of strings.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/interact.h&gt;
ssize_t ec_interact_get_completions(
    /*
     * The completions, as returned by ec_complete().
     */
    const struct ec_comp   *cmpl,
    /*
     * The pointer where the matches array will be returned.
     */
    char *                **matches_out,
    enum ec_comp_type       type_mask
);</code></pre><h2>RETURN VALUE</h2>
<p>The size of the array on success (&gt;= 0), or -1 on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_interact_print_helps</i>(3), <i>ec_interact_print_error_helps</i>(3), <i>ec_interact_print_cols</i>(3), <i>ec_interact_set_help</i>(3), <i>ec_interact_append_chars</i>(3), <i>ec_interact_set_desc</i>(3), <i>ec_interact_get_callback</i>(3), <i>ec_interact_set_callback</i>(3), <i>ec_interact_get_error_helps</i>(3), <i>ec_interact_free_completions</i>(3), <i>ec_interact_get_helps</i>(3), <i>ec_interact_free_helps</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
