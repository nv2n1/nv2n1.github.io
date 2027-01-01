---
title: "ec_editline_get_el(3)"
name: "ec_editline_get_el"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_get_el/"
description: "ec_editline_get_el – Return the wrapped editline instance attached to the ec_editline structure."
---

<p>ec_editline_get_el – Return the wrapped editline instance attached to the <i>ec_editline</i> structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
struct editline * ec_editline_get_el(
    struct ec_editline   *editline   /* The pointer to the ec_editline structure. */
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
