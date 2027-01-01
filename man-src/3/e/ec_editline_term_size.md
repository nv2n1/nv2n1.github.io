---
title: "ec_editline_term_size(3)"
name: "ec_editline_term_size"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_term_size/"
description: "ec_editline_term_size – Get terminal width and height."
---

<p>ec_editline_term_size – Get terminal width and height.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
int ec_editline_term_size(
    const struct ec_editline   *editline,  /* The pointer to the ec_editline structure. */
    /*
     * The pointer where the number of columns is stored on success.
     */
    unsigned int               *width,
    /*
     * The pointer where the number of rows is stored on success.
     */
    unsigned int               *height
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error (in this case the value pointed by width and height are not modified).</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
