---
title: "ec_parse_child(3)"
name: "ec_parse_child"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_parse_child/"
description: "ec_parse_child – Parse a string vector using a grammar tree, from a parent node."
---

<p>ec_parse_child – Parse a string vector using a grammar tree, from a parent node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/parse.h&gt;
int ec_parse_child(
    const struct ec_node     *node,    /* The grammar node. */
    struct ec_pnode          *pstate,  /* The node of the parsing tree. */
    const struct ec_strvec   *strvec   /* The input string vector. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This function is usually called from an intermediate node (like <i>ec_node_seq()</i>, <i>ec_node_or()</i>, ...) to backfill the parsing tree, which is built piece by piece while browsing the grammar tree.</p>
<p><i>ec_parse_child()</i> creates a new child in this parsing tree, and calls the parse() method for the child node, with pstate pointing to this new child. If it does not match, the child is removed in the state, else it is kept, with its possible descendants.</p> <h2>RETURN VALUE</h2>
<p>On success: the number of matched elements in the input string vector (which can be 0), or <i>EC_PARSE_NOMATCH</i> (which is a positive value) if the input does not match the grammar. On error, -1 is returned, and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>ec_pnode_len</i>(3), <i>ec_pnode_get_strvec</i>(3), <i>ec_parse</i>(3), <i>ec_parse_strvec</i>(3), <i>ec_pnode</i>(3), <i>ec_pnode_free_children</i>(3), <i>ec_pnode_get_root</i>(3), <i>ec_pnode_get_parent</i>(3), <i>ec_pnode_find_next</i>(3), <i>ec_pnode_get_first_child</i>(3), <i>ec_pnode_free</i>(3), <i>ec_pnode_dup</i>(3), <i>ec_pnode_matches</i>(3), <i>ec_pnode_dump</i>(3), <i>ec_pnode_unlink_child</i>(3), <i>ec_pnode_next</i>(3), <i>ec_pnode_del_last_child</i>(3), <i>ec_pnode_link_child</i>(3), <i>ec_pnode_count</i>(3), <i>ec_pnode_get_attrs</i>(3), <i>ec_pnode_get_last_child</i>(3), <i>ec_pnode_get_node</i>(3), <i>ec_pnode_find</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
