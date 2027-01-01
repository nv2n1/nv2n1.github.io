---
title: "ec_node_file_set_ops(3)"
name: "ec_node_file_set_ops"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_file_set_ops/"
description: "ec_node_file_set_ops – Set custom file operations for testing."
---

<p>ec_node_file_set_ops – Set custom file operations for testing.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_file.h&gt;
void ec_node_file_set_ops(
    const struct ec_node_file_ops   *ops
);</code></pre><h2>STRUCTURES</h2>
<pre><b></b>
<b>struct ec_node_file_ops {</b>
<b></b>
};
<b></b></pre>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
