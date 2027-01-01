---
title: "ec_editline_get_node(3)"
name: "ec_editline_get_node"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_get_node/"
description: "ec_editline_get_node – Return the ecoli node attached to the editline structure."
---

<p>ec_editline_get_node – Return the ecoli node attached to the editline structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
const struct ec_node * ec_editline_get_node(
    const struct ec_editline   *editline   /* The pointer to the ec_editline structure. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The pointer to the <i>ec_node</i>.</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
