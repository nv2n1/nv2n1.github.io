---
title: "ec_node_uint(3)"
name: "ec_node_uint"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_uint/"
description: "ec_node_uint – Create an unsigned integer node."
---

<p>ec_node_uint – Create an unsigned integer node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_int.h&gt;
struct ec_node * ec_node_uint(
    const char   *id,    /* The node identifier. */
    uint64_t      min,   /* The minimum valid value (included). */
    uint64_t      max,   /* The maximum valid value (included). */
    /*
     * The base to use for parsing. If 0, try to guess from prefix.
     */
    unsigned int  base
);</code></pre><h2>RETURN VALUE</h2>
<p>The node, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_int</i>(3), <i>ec_node_uint_getval</i>(3), <i>ec_node_int_getval</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
