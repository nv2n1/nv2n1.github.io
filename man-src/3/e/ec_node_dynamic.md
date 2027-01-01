---
title: "ec_node_dynamic(3)"
name: "ec_node_dynamic"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_dynamic/"
description: "ec_node_dynamic – Dynamic node where parsing/validation is done in a user-provided callback."
---

<p>ec_node_dynamic – Dynamic node where parsing/validation is done in a user-provided callback.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_dynamic.h&gt;
struct ec_node * ec_node_dynamic(
    const char              *id,
    ec_node_dynamic_build_t  build,
    void                    *opaque
);</code></pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
