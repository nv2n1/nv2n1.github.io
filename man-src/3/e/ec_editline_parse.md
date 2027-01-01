---
title: "ec_editline_parse(3)"
name: "ec_editline_parse"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_parse/"
description: "ec_editline_parse – Get a line interactively (with completion), and parse it."
---

<p>ec_editline_parse – Get a line interactively (with completion), and parse it.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
struct ec_pnode * ec_editline_parse(
    struct ec_editline   *editline   /* The pointer to the ec_editline structure. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Similar to <i>ec_editline_gets()</i>, except that the string result is parsed using the grammar node on success.</p> <h2>RETURN VALUE</h2>
<p>An allocated <i>ec_pnode</i> containing the parse result. It must be freed by the caller using <i>ec_pnode_free()</i>. Return NULL on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
