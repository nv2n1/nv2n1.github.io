---
title: "ec_node_sh_lex(3)"
name: "ec_node_sh_lex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_sh_lex/"
description: "ec_node_sh_lex – Create a shell lexer node."
---

<p>ec_node_sh_lex – Create a shell lexer node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_sh_lex.h&gt;
struct ec_node * ec_node_sh_lex(
    const char       *id,     /* The node identifier. */
    /*
     * The child node. It is consumed and will be freed when the parent is
     * freed, or immediately on error.
     */
    struct ec_node   *child
);</code></pre><h2>DESCRIPTION</h2>
<p>This node tokenizes the input using shell-like lexing rules (handling quotes, escapes, etc.) and passes the resulting tokens to the child node.</p> <h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_sh_lex_expand</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
