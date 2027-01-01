---
title: "ec_node_re(3)"
name: "ec_node_re"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_re/"
description: "ec_node_re – Create a regular expression node."
---

<p>ec_node_re – Create a regular expression node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_re.h&gt;
struct ec_node * ec_node_re(
    const char   *id,   /* The node identifier. */
    /*
     * The regular expression pattern (POSIX extended regex).
     */
    const char   *str
);</code></pre><h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_re_set_regexp</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
