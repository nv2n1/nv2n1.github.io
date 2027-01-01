---
title: "ec_node(3)"
name: "ec_node"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node/"
description: "ec_node – Create a new node from its type name."
---

<p>ec_node – Create a new node from its type name.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node.h&gt;
struct ec_node * ec_node(
    const char   *typename,  /* The type name of the node to create. */
    const char   *id         /* The node identifier. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This function is typically called from user code, for node types that do not provide a specific constructor.</p> <h2>RETURN VALUE</h2>
<p>The new node on success, or NULL on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_check_type</i>(3), <i>ec_node_iter</i>(3), <i>ec_node_attrs</i>(3), <i>ec_node_find</i>(3), <i>ec_node_type_name</i>(3), <i>ec_node_free</i>(3), <i>ec_node_id</i>(3), <i>ec_node_type_dump</i>(3), <i>ec_node_get_config</i>(3), <i>ec_node_schema_dump</i>(3), <i>ec_node_priv</i>(3), <i>ec_node_type_lookup</i>(3), <i>ec_node_clone</i>(3), <i>ec_node_dump</i>(3), <i>ec_node_desc</i>(3), <i>ec_node_iter_free</i>(3), <i>ec_node_iter_get_parent</i>(3), <i>ec_node_from_type</i>(3), <i>ec_node_type</i>(3), <i>ec_node_iter_next</i>(3), <i>ec_node_type_schema</i>(3), <i>ec_node_get_children_count</i>(3), <i>ec_node_get_type_name</i>(3), <i>ec_node_type_register</i>(3), <i>ec_node_set_config</i>(3), <i>ec_node_iter_get_node</i>(3), <i>ec_node_get_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
