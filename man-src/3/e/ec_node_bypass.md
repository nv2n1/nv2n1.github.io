---
title: "ec_node_bypass(3)"
name: "ec_node_bypass"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_bypass/"
description: "ec_node_bypass – A node that does nothing other than calling the child node."
---

<p>ec_node_bypass – A node that does nothing other than calling the child node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_bypass.h&gt;
struct ec_node * ec_node_bypass(
    const char       *id,
    struct ec_node   *node
);</code></pre><h2>DESCRIPTION</h2>
<p>It can be helpful to build loops in a node graph.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_bypass_set_child</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
