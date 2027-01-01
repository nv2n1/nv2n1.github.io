---
title: "ec_node_str(3)"
name: "ec_node_str"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_str/"
description: "ec_node_str – Create a string node that matches a specific string."
---

<p>ec_node_str – Create a string node that matches a specific string.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_str.h&gt;
struct ec_node * ec_node_str(
    const char   *id,   /* The node identifier. */
    const char   *str   /* The string to match. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_str_set_str</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
