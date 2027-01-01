---
title: "ec_pnode_len(3)"
name: "ec_pnode_len"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_pnode_len/"
description: "ec_pnode_len – Get the number of strings in the parsed string vector."
---

<p>ec_pnode_len – Get the number of strings in the parsed string vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/parse.h&gt;
size_t ec_pnode_len(
    const struct ec_pnode   *pnode   /* A node in the parsing tree. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The number of strings in the parsed string vector, or 0 if the node is NULL or has no string vector.</p> <h2>SEE ALSO</h2>
<p><i>ec_pnode_get_strvec</i>(3), <i>ec_parse</i>(3), <i>ec_parse_strvec</i>(3), <i>ec_pnode</i>(3), <i>ec_pnode_free_children</i>(3), <i>ec_pnode_get_root</i>(3), <i>ec_pnode_get_parent</i>(3), <i>ec_pnode_find_next</i>(3), <i>ec_pnode_get_first_child</i>(3), <i>ec_pnode_free</i>(3), <i>ec_pnode_dup</i>(3), <i>ec_pnode_matches</i>(3), <i>ec_pnode_dump</i>(3), <i>ec_pnode_unlink_child</i>(3), <i>ec_pnode_next</i>(3), <i>ec_pnode_del_last_child</i>(3), <i>ec_pnode_link_child</i>(3), <i>ec_pnode_count</i>(3), <i>ec_pnode_get_attrs</i>(3), <i>ec_pnode_get_last_child</i>(3), <i>ec_pnode_get_node</i>(3), <i>ec_pnode_find</i>(3), <i>ec_parse_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
