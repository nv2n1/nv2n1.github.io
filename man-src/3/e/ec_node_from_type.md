---
title: "ec_node_from_type(3)"
name: "ec_node_from_type"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_from_type/"
description: "ec_node_from_type – Create a new node when the type is known."
---

<p>ec_node_from_type – Create a new node when the type is known.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node.h&gt;
struct ec_node * ec_node_from_type(
    const struct ec_node_type   *type,  /* The type of the node to create. */
    const char                  *id     /* The node identifier. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This function is typically called from the node constructor.</p> <h2>STRUCTURES</h2>
<pre>A structure describing a grammar node type.
It is usually defined as a static const structure in the code defining a new grammar node type. Examples can be found in <b>ecoli_node_&lt;type&gt;.c</b> files.
<b></b>
<b>struct ec_node_type {</b>
<b></b>
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>The new node on success, or NULL on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_check_type</i>(3), <i>ec_node_iter</i>(3), <i>ec_node_attrs</i>(3), <i>ec_node_find</i>(3), <i>ec_node_type_name</i>(3), <i>ec_node_free</i>(3), <i>ec_node_id</i>(3), <i>ec_node_type_dump</i>(3), <i>ec_node_get_config</i>(3), <i>ec_node_schema_dump</i>(3), <i>ec_node_priv</i>(3), <i>ec_node_type_lookup</i>(3), <i>ec_node_clone</i>(3), <i>ec_node_dump</i>(3), <i>ec_node_desc</i>(3), <i>ec_node_iter_free</i>(3), <i>ec_node_iter_get_parent</i>(3), <i>ec_node_type</i>(3), <i>ec_node_iter_next</i>(3), <i>ec_node_type_schema</i>(3), <i>ec_node</i>(3), <i>ec_node_get_children_count</i>(3), <i>ec_node_get_type_name</i>(3), <i>ec_node_type_register</i>(3), <i>ec_node_set_config</i>(3), <i>ec_node_iter_get_node</i>(3), <i>ec_node_get_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
