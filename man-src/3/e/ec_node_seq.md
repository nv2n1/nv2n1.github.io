---
title: "ec_node_seq(3)"
name: "ec_node_seq"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_seq/"
description: "ec_node_seq – Create an empty sequence node."
---

<p>ec_node_seq – Create an empty sequence node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_seq.h&gt;
struct ec_node * ec_node_seq(
    const char   *id   /* The node identifier. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Use <i>ec_node_seq_add()</i> to add children.</p> <h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_seq_add</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
