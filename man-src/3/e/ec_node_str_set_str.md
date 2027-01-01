---
title: "ec_node_str_set_str(3)"
name: "ec_node_str_set_str"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_str_set_str/"
description: "ec_node_str_set_str – Set the string to match on a string node."
---

<p>ec_node_str_set_str – Set the string to match on a string node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_str.h&gt;
int ec_node_str_set_str(
    struct ec_node   *node,  /* The string node. */
    const char       *str    /* The string to match. It is duplicated internally. */
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_str</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
