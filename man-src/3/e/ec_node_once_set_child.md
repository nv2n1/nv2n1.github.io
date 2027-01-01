---
title: "ec_node_once_set_child(3)"
name: "ec_node_once_set_child"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_once_set_child/"
description: "ec_node_once_set_child – Set the child of a once node."
---

<p>ec_node_once_set_child – Set the child of a once node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_once.h&gt;
int ec_node_once_set_child(
    struct ec_node   *node,
    struct ec_node   *child
);</code></pre><h2>DESCRIPTION</h2>
<p>On error, the child is freed.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_once</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
