---
title: "ec_init_register(3)"
name: "ec_init_register"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_init_register/"
description: "ec_init_register – Register an initialization function."
---

<p>ec_init_register – Register an initialization function.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/init.h&gt;
void ec_init_register(
    /*
     * A pointer to an ec_init structure to be registered.
     */
    struct ec_init   *test
);</code></pre><h2>STRUCTURES</h2>
<pre>A structure describing initialization callbacks.
<b></b>
<b>struct ec_init {</b>
<b></b>
};
<b></b></pre> <h2>SEE ALSO</h2>
<p><i>ec_exit</i>(3), <i>ec_init</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
