---
title: "ec_parse_strvec(3)"
name: "ec_parse_strvec"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_parse_strvec/"
description: "ec_parse_strvec – Parse a string vector using a grammar tree."
---

<p>ec_parse_strvec – Parse a string vector using a grammar tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/parse.h&gt;
struct ec_pnode * ec_parse_strvec(
    const struct ec_node     *node,    /* The grammar node. */
    const struct ec_strvec   *strvec   /* The input string vector. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Generate a parsing tree by parsing the input string vector using the given grammar tree.</p>
<p>The parsing tree is composed of <i>ec_pnode</i>, and each of them is associated with a <i>ec_node</i> (the grammar node), to the string vector that matched the subtree, and to optional attributes.</p>
<p>When the input matches the grammar tree, the string vector associated to the root node of the returned parsing tree is the same than the strvec argument. Calling <i>ec_pnode_matches()</i> on this tree returns true.</p>
<p>If the input does not match the grammar tree, the returned parsing tree only contains one root node, with no associated string vector. Calling <i>ec_pnode_matches()</i> on this tree returns false.</p> <h2>RETURN VALUE</h2>
<p>A parsing tree, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_pnode_len</i>(3), <i>ec_pnode_get_strvec</i>(3), <i>ec_parse</i>(3), <i>ec_pnode</i>(3), <i>ec_pnode_free_children</i>(3), <i>ec_pnode_get_root</i>(3), <i>ec_pnode_get_parent</i>(3), <i>ec_pnode_find_next</i>(3), <i>ec_pnode_get_first_child</i>(3), <i>ec_pnode_free</i>(3), <i>ec_pnode_dup</i>(3), <i>ec_pnode_matches</i>(3), <i>ec_pnode_dump</i>(3), <i>ec_pnode_unlink_child</i>(3), <i>ec_pnode_next</i>(3), <i>ec_pnode_del_last_child</i>(3), <i>ec_pnode_link_child</i>(3), <i>ec_pnode_count</i>(3), <i>ec_pnode_get_attrs</i>(3), <i>ec_pnode_get_last_child</i>(3), <i>ec_pnode_get_node</i>(3), <i>ec_pnode_find</i>(3), <i>ec_parse_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
