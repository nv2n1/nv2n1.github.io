---
title: "ec_htable_force_seed(3)"
name: "ec_htable_force_seed"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_htable_force_seed/"
description: "ec_htable_force_seed – Force a seed for the hash function."
---

<p>ec_htable_force_seed – Force a seed for the hash function.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/htable.h&gt;
void ec_htable_force_seed(
    uint32_t  seed   /* The seed value. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This function must be called <b>before</b><i>ec_init()</i>. By default, a random value is determined during <i>ec_init()</i>.</p> <h2>SEE ALSO</h2>
<p><i>ec_htable_iter_get_key</i>(3), <i>ec_htable_iter_get_val</i>(3), <i>ec_htable_iter_next</i>(3), <i>ec_htable_has_key</i>(3), <i>ec_htable_len</i>(3), <i>ec_htable</i>(3), <i>ec_htable_dup</i>(3), <i>ec_htable_iter_get_key_len</i>(3), <i>ec_htable_dump</i>(3), <i>ec_htable_del</i>(3), <i>ec_htable_set</i>(3), <i>ec_htable_get</i>(3), <i>ec_htable_free</i>(3), <i>ec_htable_iter</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
