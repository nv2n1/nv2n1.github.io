---
title: "ec_editline_complete(3)"
name: "ec_editline_complete"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_complete/"
description: "ec_editline_complete – Default completion callback used by editline."
---

<p>ec_editline_complete – Default completion callback used by editline.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
int ec_editline_complete(
    struct editline   *el,  /* The pointer to libedit Editline structure. */
    int                c    /* The character used to complete. */
);</code></pre><h2>DESCRIPTION</h2>
<p>It displays the list of completions with TAB, and a contextual help with '?'.</p> <h2>RETURN VALUE</h2>
<p>An editline error code: CC_REFRESH, CC_ERROR, or CC_REDISPLAY.</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
