---
title: "ec_yaml_import(3)"
name: "ec_yaml_import"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_yaml_import/"
description: "ec_yaml_import – Parse a YAML file and build an ec_node tree from it."
---

<p>ec_yaml_import – Parse a YAML file and build an <i>ec_node</i> tree from it.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/yaml.h&gt;
struct ec_node * ec_yaml_import(
    const char   *filename   /* The path to the file to be parsed. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The ec_node tree on success, or NULL on error (errno is set). The returned node must be freed by the caller with <i>ec_node_free()</i>.</p> <h2>SEE ALSO</h2>
<p><i>ec_yaml_export</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
