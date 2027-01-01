---
title: "ec_editline_set_node(3)"
name: "ec_editline_set_node"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_set_node/"
description: "ec_editline_set_node – Attach an ecoli node to the editline structure."
---

<p>ec_editline_set_node – Attach an ecoli node to the editline structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
int ec_editline_set_node(
    struct ec_editline     *editline,  /* The pointer to the ec_editline structure. */
    /*
     * The pointer to the sh_lex ec_node to use as grammar.
     */
    const struct ec_node   *node
);</code></pre><h2>DESCRIPTION</h2>
<p>This node must be an sh_lex node, with its grammar subtree. It will be used for completion and contextual help. The contextual help description is attached as a string to nodes using a node attribute EC_EDITLINE_HELP_ATTR.</p> <h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error. errno is set to EINVAL if the node is not of type sh_lex.</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
