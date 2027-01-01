---
title: "ec_editline_curline(3)"
name: "ec_editline_curline"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_curline/"
description: "ec_editline_curline – Get the current edited line."
---

<p>ec_editline_curline – Get the current edited line.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
char * ec_editline_curline(
    const struct ec_editline   *editline,           /* The pointer to the ec_editline structure. */
    /*
     * If true, remove all characters starting from cursor (included).
     */
    bool                        trim_after_cursor
);</code></pre><h2>RETURN VALUE</h2>
<p>An allocated string containing the current line. It must be freed by the user. Return NULL on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
