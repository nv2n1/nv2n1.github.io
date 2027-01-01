---
title: "ec_node_type_register(3)"
name: "ec_node_type_register"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_type_register/"
description: "ec_node_type_register – Register a node type."
---

<p>ec_node_type_register – Register a node type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node.h&gt;
int ec_node_type_register(
    struct ec_node_type   *type,      /* The node type to be registered. */
    bool                   override   /* Allow the registration of an existing type. */
);</code></pre><h2>DESCRIPTION</h2>
<p>The name of the type being registered is a unique identifier. However, it is possible to force the registration of a type with an existing name by setting &quot;override&quot; to true. Note that the initial type is not removed from the list, instead the new one is added before in the list.</p> <h2>STRUCTURES</h2>
<pre>A structure describing a grammar node type.
It is usually defined as a static const structure in the code defining a new grammar node type. Examples can be found in <b>ecoli_node_&lt;type&gt;.c</b> files.
<b></b>
<b>struct ec_node_type {</b>
<b></b>
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>0 on success, negative value on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_check_type</i>(3), <i>ec_node_iter</i>(3), <i>ec_node_attrs</i>(3), <i>ec_node_find</i>(3), <i>ec_node_type_name</i>(3), <i>ec_node_free</i>(3), <i>ec_node_id</i>(3), <i>ec_node_type_dump</i>(3), <i>ec_node_get_config</i>(3), <i>ec_node_schema_dump</i>(3), <i>ec_node_priv</i>(3), <i>ec_node_type_lookup</i>(3), <i>ec_node_clone</i>(3), <i>ec_node_dump</i>(3), <i>ec_node_desc</i>(3), <i>ec_node_iter_free</i>(3), <i>ec_node_iter_get_parent</i>(3), <i>ec_node_from_type</i>(3), <i>ec_node_type</i>(3), <i>ec_node_iter_next</i>(3), <i>ec_node_type_schema</i>(3), <i>ec_node</i>(3), <i>ec_node_get_children_count</i>(3), <i>ec_node_get_type_name</i>(3), <i>ec_node_set_config</i>(3), <i>ec_node_iter_get_node</i>(3), <i>ec_node_get_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
