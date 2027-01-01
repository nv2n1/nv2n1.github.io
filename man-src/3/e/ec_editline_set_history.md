---
title: "ec_editline_set_history(3)"
name: "ec_editline_set_history"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_set_history/"
description: "ec_editline_set_history – Change the history size."
---

<p>ec_editline_set_history – Change the history size.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
int ec_editline_set_history(
    struct ec_editline   *editline,   /* The pointer to the ec_editline structure. */
    size_t                hist_size,  /* The desired size of the history. */
    /*
     * Optional file path to load and write the history to.
     */
    const char           *hist_file
);</code></pre><h2>DESCRIPTION</h2>
<p>The default behavior is to have a history whose size is <i>EC_EDITLINE_HISTORY_SIZE</i>. This can be changed with this function.</p> <h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
