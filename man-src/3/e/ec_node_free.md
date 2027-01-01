---
title: "ec_node_free(3)"
name: "ec_node_free"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_free/"
description: "ec_node_free – Decrement node reference counter and free the node if it is the last reference."
---

<p>ec_node_free – Decrement node reference counter and free the node if it is the last reference.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node.h&gt;
void ec_node_free(
    struct ec_node   *node   /* The grammar node to free. */
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_node_check_type</i>(3), <i>ec_node_iter</i>(3), <i>ec_node_attrs</i>(3), <i>ec_node_find</i>(3), <i>ec_node_type_name</i>(3), <i>ec_node_id</i>(3), <i>ec_node_type_dump</i>(3), <i>ec_node_get_config</i>(3), <i>ec_node_schema_dump</i>(3), <i>ec_node_priv</i>(3), <i>ec_node_type_lookup</i>(3), <i>ec_node_clone</i>(3), <i>ec_node_dump</i>(3), <i>ec_node_desc</i>(3), <i>ec_node_iter_free</i>(3), <i>ec_node_iter_get_parent</i>(3), <i>ec_node_from_type</i>(3), <i>ec_node_type</i>(3), <i>ec_node_iter_next</i>(3), <i>ec_node_type_schema</i>(3), <i>ec_node</i>(3), <i>ec_node_get_children_count</i>(3), <i>ec_node_get_type_name</i>(3), <i>ec_node_type_register</i>(3), <i>ec_node_set_config</i>(3), <i>ec_node_iter_get_node</i>(3), <i>ec_node_get_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
