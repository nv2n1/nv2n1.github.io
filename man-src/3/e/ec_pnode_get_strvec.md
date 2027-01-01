---
title: "ec_pnode_get_strvec(3)"
name: "ec_pnode_get_strvec"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_pnode_get_strvec/"
description: "ec_pnode_get_strvec – Get the string vector associated with a parsing node."
---

<p>ec_pnode_get_strvec – Get the string vector associated with a parsing node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/parse.h&gt;
const struct ec_strvec * ec_pnode_get_strvec(
    /*
     * The parsing node. If NULL, the function returns NULL.
     */
    const struct ec_pnode   *pnode
);</code></pre><h2>DESCRIPTION</h2>
<p>When an input is parsed successfully (i.e., the input string vector matches the grammar tree), the matching string vector is copied inside the associated parsing node.</p>
<p>For instance, parsing the input <b>[&quot;foo&quot;, &quot;bar&quot;]</b> on a grammar which is a sequence of strings, the attached string vector will be <b>[&quot;foo&quot;, &quot;bar&quot;]</b> on the root pnode, <b>[&quot;foo&quot;]</b> on the first leaf, and <b>[&quot;bar&quot;]</b> on the second leaf.</p>
<p>If the parsing tree does not match (see <i>ec_pnode_matches()</i>), the associated string vector is NULL.</p> <h2>RETURN VALUE</h2>
<p>The string vector associated with the parsing node, or NULL if the node is not yet parsed (this happens when building the parsing tree), or if the parsing tree does not match the input.</p> <h2>SEE ALSO</h2>
<p><i>ec_pnode_len</i>(3), <i>ec_parse</i>(3), <i>ec_parse_strvec</i>(3), <i>ec_pnode</i>(3), <i>ec_pnode_free_children</i>(3), <i>ec_pnode_get_root</i>(3), <i>ec_pnode_get_parent</i>(3), <i>ec_pnode_find_next</i>(3), <i>ec_pnode_get_first_child</i>(3), <i>ec_pnode_free</i>(3), <i>ec_pnode_dup</i>(3), <i>ec_pnode_matches</i>(3), <i>ec_pnode_dump</i>(3), <i>ec_pnode_unlink_child</i>(3), <i>ec_pnode_next</i>(3), <i>ec_pnode_del_last_child</i>(3), <i>ec_pnode_link_child</i>(3), <i>ec_pnode_count</i>(3), <i>ec_pnode_get_attrs</i>(3), <i>ec_pnode_get_last_child</i>(3), <i>ec_pnode_get_node</i>(3), <i>ec_pnode_find</i>(3), <i>ec_parse_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
