---
title: "ec_node_type_schema(3)"
name: "ec_node_type_schema"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_type_schema/"
description: "ec_node_type_schema – Get the config schema of a node type."
---

<p>ec_node_type_schema – Get the config schema of a node type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node.h&gt;
const struct ec_config_schema * ec_node_type_schema(
    const struct ec_node_type   *type   /* The node type. */
);</code></pre><h2>STRUCTURES</h2>
<pre>A structure describing a grammar node type.
It is usually defined as a static const structure in the code defining a new grammar node type. Examples can be found in <b>ecoli_node_&lt;type&gt;.c</b> files.
<b></b>
<b>struct ec_node_type {</b>
<b></b>
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>The (read-only) config schema of the node type, or NULL if the node type has no config schema.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_check_type</i>(3), <i>ec_node_iter</i>(3), <i>ec_node_attrs</i>(3), <i>ec_node_find</i>(3), <i>ec_node_type_name</i>(3), <i>ec_node_free</i>(3), <i>ec_node_id</i>(3), <i>ec_node_type_dump</i>(3), <i>ec_node_get_config</i>(3), <i>ec_node_schema_dump</i>(3), <i>ec_node_priv</i>(3), <i>ec_node_type_lookup</i>(3), <i>ec_node_clone</i>(3), <i>ec_node_dump</i>(3), <i>ec_node_desc</i>(3), <i>ec_node_iter_free</i>(3), <i>ec_node_iter_get_parent</i>(3), <i>ec_node_from_type</i>(3), <i>ec_node_type</i>(3), <i>ec_node_iter_next</i>(3), <i>ec_node</i>(3), <i>ec_node_get_children_count</i>(3), <i>ec_node_get_type_name</i>(3), <i>ec_node_type_register</i>(3), <i>ec_node_set_config</i>(3), <i>ec_node_iter_get_node</i>(3), <i>ec_node_get_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
