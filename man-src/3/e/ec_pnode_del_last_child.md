---
title: "ec_pnode_del_last_child(3)"
name: "ec_pnode_del_last_child"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_pnode_del_last_child/"
description: "ec_pnode_del_last_child – Unlink and free the last child."
---

<p>ec_pnode_del_last_child – Unlink and free the last child.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/parse.h&gt;
void ec_pnode_del_last_child(
    /*
     * A node in the parsing tree which has at least one child.
     */
    struct ec_pnode   *pnode
);</code></pre><h2>DESCRIPTION</h2>
<p>Shortcut to unlink and free the last child of a node. It is a quite common operation in intermediate nodes (like <i>ec_node_seq()</i>, <i>ec_node_many()</i>, ...) to remove a subtree that was temporarily added during the completion process.</p> <h2>SEE ALSO</h2>
<p><i>ec_pnode_len</i>(3), <i>ec_pnode_get_strvec</i>(3), <i>ec_parse</i>(3), <i>ec_parse_strvec</i>(3), <i>ec_pnode</i>(3), <i>ec_pnode_free_children</i>(3), <i>ec_pnode_get_root</i>(3), <i>ec_pnode_get_parent</i>(3), <i>ec_pnode_find_next</i>(3), <i>ec_pnode_get_first_child</i>(3), <i>ec_pnode_free</i>(3), <i>ec_pnode_dup</i>(3), <i>ec_pnode_matches</i>(3), <i>ec_pnode_dump</i>(3), <i>ec_pnode_unlink_child</i>(3), <i>ec_pnode_next</i>(3), <i>ec_pnode_link_child</i>(3), <i>ec_pnode_count</i>(3), <i>ec_pnode_get_attrs</i>(3), <i>ec_pnode_get_last_child</i>(3), <i>ec_pnode_get_node</i>(3), <i>ec_pnode_find</i>(3), <i>ec_parse_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
