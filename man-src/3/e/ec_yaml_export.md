---
title: "ec_yaml_export(3)"
name: "ec_yaml_export"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_yaml_export/"
description: "ec_yaml_export – Export an ec_node tree to a YAML formatted stream."
---

<p>ec_yaml_export – Export an <i>ec_node</i> tree to a YAML formatted stream.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/yaml.h&gt;
int ec_yaml_export(
    /*
     * The output stream where YAML content will be written.
     */
    FILE                   *out,
    const struct ec_node   *node   /* The root node of the grammar tree to export. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This function traverses the <i>ec_node</i> tree and outputs a YAML representation of the grammar structure including node type, id, help, attributes and configuration. The output can be used as a template or documentation for grammar definitions.</p> <h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_yaml_import</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
