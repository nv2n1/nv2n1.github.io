---
title: "ec_parse(3)"
name: "ec_parse"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_parse/"
description: "ec_parse – Parse a string using a grammar tree."
---

<p>ec_parse – Parse a string using a grammar tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/parse.h&gt;
struct ec_pnode * ec_parse(
    const struct ec_node   *node,  /* The grammar node. */
    const char             *str    /* The input string. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This is equivalent to calling <i>ec_parse_strvec()</i> on the same node, with a string vector containing only the argument string str.</p> <h2>RETURN VALUE</h2>
<p>A parsing tree, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_pnode_len</i>(3), <i>ec_pnode_get_strvec</i>(3), <i>ec_parse_strvec</i>(3), <i>ec_pnode</i>(3), <i>ec_pnode_free_children</i>(3), <i>ec_pnode_get_root</i>(3), <i>ec_pnode_get_parent</i>(3), <i>ec_pnode_find_next</i>(3), <i>ec_pnode_get_first_child</i>(3), <i>ec_pnode_free</i>(3), <i>ec_pnode_dup</i>(3), <i>ec_pnode_matches</i>(3), <i>ec_pnode_dump</i>(3), <i>ec_pnode_unlink_child</i>(3), <i>ec_pnode_next</i>(3), <i>ec_pnode_del_last_child</i>(3), <i>ec_pnode_link_child</i>(3), <i>ec_pnode_count</i>(3), <i>ec_pnode_get_attrs</i>(3), <i>ec_pnode_get_last_child</i>(3), <i>ec_pnode_get_node</i>(3), <i>ec_pnode_find</i>(3), <i>ec_parse_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
