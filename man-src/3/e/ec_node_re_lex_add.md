---
title: "ec_node_re_lex_add(3)"
name: "ec_node_re_lex_add"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_re_lex_add/"
description: "ec_node_re_lex_add – Add a token pattern to a regex lexer node."
---

<p>ec_node_re_lex_add – Add a token pattern to a regex lexer node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_re_lex.h&gt;
int ec_node_re_lex_add(
    struct ec_node   *gen_node,   /* The regex lexer node. */
    /*
     * The regular expression pattern for matching tokens.
     */
    const char       *pattern,
    /*
     * If non-zero, include matched tokens in the output; if zero, discard
     * them.
     */
    int               keep,
    /*
     * Optional attribute name to attach to matched tokens, or NULL.
     */
    const char       *attr_name
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_re_lex</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
