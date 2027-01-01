---
title: "ec_node_or_add(3)"
name: "ec_node_or_add"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_or_add/"
description: "ec_node_or_add – Add a child to an \"or\" node."
---

<p>ec_node_or_add – Add a child to an &quot;or&quot; node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_or.h&gt;
int ec_node_or_add(
    struct ec_node   *node,
    struct ec_node   *child
);</code></pre><h2>DESCRIPTION</h2>
<p>The child is consumed and will be freed when the parent is freed, or immediately on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_or</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
