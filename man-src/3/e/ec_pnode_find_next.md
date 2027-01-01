---
title: "ec_pnode_find_next(3)"
name: "ec_pnode_find_next"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_pnode_find_next/"
description: "ec_pnode_find_next – Find the next node matching an identifier."
---

<p>ec_pnode_find_next – Find the next node matching an identifier.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/parse.h&gt;
const struct ec_pnode * ec_pnode_find_next(
    /*
     * The root of the search, as passed to ec_pnode_find().
     */
    const struct ec_pnode   *root,
    const struct ec_pnode   *prev,           /* The node returned by the previous search. */
    const char              *id,             /* The node identifier string to match. */
    /*
     * True to iterate the children of "prev", false to skip them.
     */
    bool                     iter_children
);</code></pre><h2>DESCRIPTION</h2>
<p>After a successful call to <i>ec_pnode_find()</i> or <i>ec_pnode_find_next()</i>, it is possible to get the next node that has the specified id. There are 2 options:continue the depth-first search where it was interrupted.</p>
<p>skip the children of the current node, and continue the depth-first search.</p> <h2>RETURN VALUE</h2>
<p>The next node matching the identifier, or NULL if not found.</p> <h2>SEE ALSO</h2>
<p><i>ec_pnode_len</i>(3), <i>ec_pnode_get_strvec</i>(3), <i>ec_parse</i>(3), <i>ec_parse_strvec</i>(3), <i>ec_pnode</i>(3), <i>ec_pnode_free_children</i>(3), <i>ec_pnode_get_root</i>(3), <i>ec_pnode_get_parent</i>(3), <i>ec_pnode_get_first_child</i>(3), <i>ec_pnode_free</i>(3), <i>ec_pnode_dup</i>(3), <i>ec_pnode_matches</i>(3), <i>ec_pnode_dump</i>(3), <i>ec_pnode_unlink_child</i>(3), <i>ec_pnode_next</i>(3), <i>ec_pnode_del_last_child</i>(3), <i>ec_pnode_link_child</i>(3), <i>ec_pnode_count</i>(3), <i>ec_pnode_get_attrs</i>(3), <i>ec_pnode_get_last_child</i>(3), <i>ec_pnode_get_node</i>(3), <i>ec_pnode_find</i>(3), <i>ec_parse_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
