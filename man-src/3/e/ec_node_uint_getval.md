---
title: "ec_node_uint_getval(3)"
name: "ec_node_uint_getval"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_uint_getval/"
description: "ec_node_uint_getval – Get the value of a parsed unsigned integer."
---

<p>ec_node_uint_getval – Get the value of a parsed unsigned integer.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_int.h&gt;
int ec_node_uint_getval(
    const struct ec_node   *node,    /* The unsigned integer node. */
    const char             *str,     /* The string to parse. */
    /*
     * Pointer where the result will be stored on success.
     */
    uint64_t               *result
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_int</i>(3), <i>ec_node_uint</i>(3), <i>ec_node_int_getval</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
