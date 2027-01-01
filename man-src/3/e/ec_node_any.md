---
title: "ec_node_any(3)"
name: "ec_node_any"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_any/"
description: "ec_node_any – Create a \"any\" node."
---

<p>ec_node_any – Create a &quot;any&quot; node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_any.h&gt;
struct ec_node * ec_node_any(
    const char   *id,    /* The node identifier. */
    const char   *attr   /* The strvec attribute to match, or NULL. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This node always matches 1 string in the vector. An optional strvec attribute can be checked too. These attributes are usually set by a lexer node.</p> <h2>RETURN VALUE</h2>
<p>The ecoli node.</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
