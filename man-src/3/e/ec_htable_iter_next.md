---
title: "ec_htable_iter_next(3)"
name: "ec_htable_iter_next"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_htable_iter_next/"
description: "ec_htable_iter_next – Make the iterator point to the next element in the hash table."
---

<p>ec_htable_iter_next – Make the iterator point to the next element in the hash table.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/htable.h&gt;
struct ec_htable_elt_ref * ec_htable_iter_next(
    struct ec_htable_elt_ref   *iter   /* The hash table iterator. */
);</code></pre><h2>RETURN VALUE</h2>
<p>An iterator element, or NULL if there is no more element.</p> <h2>SEE ALSO</h2>
<p><i>ec_htable_iter_get_key</i>(3), <i>ec_htable_iter_get_val</i>(3), <i>ec_htable_has_key</i>(3), <i>ec_htable_len</i>(3), <i>ec_htable</i>(3), <i>ec_htable_force_seed</i>(3), <i>ec_htable_dup</i>(3), <i>ec_htable_iter_get_key_len</i>(3), <i>ec_htable_dump</i>(3), <i>ec_htable_del</i>(3), <i>ec_htable_set</i>(3), <i>ec_htable_get</i>(3), <i>ec_htable_free</i>(3), <i>ec_htable_iter</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
