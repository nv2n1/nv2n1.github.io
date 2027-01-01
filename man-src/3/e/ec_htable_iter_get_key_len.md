---
title: "ec_htable_iter_get_key_len(3)"
name: "ec_htable_iter_get_key_len"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_htable_iter_get_key_len/"
description: "ec_htable_iter_get_key_len – Get the key length of the current element."
---

<p>ec_htable_iter_get_key_len – Get the key length of the current element.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/htable.h&gt;
size_t ec_htable_iter_get_key_len(
    const struct ec_htable_elt_ref   *iter   /* The hash table iterator. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The current element key length, or 0 if the iterator points to an invalid element.</p> <h2>SEE ALSO</h2>
<p><i>ec_htable_iter_get_key</i>(3), <i>ec_htable_iter_get_val</i>(3), <i>ec_htable_iter_next</i>(3), <i>ec_htable_has_key</i>(3), <i>ec_htable_len</i>(3), <i>ec_htable</i>(3), <i>ec_htable_force_seed</i>(3), <i>ec_htable_dup</i>(3), <i>ec_htable_dump</i>(3), <i>ec_htable_del</i>(3), <i>ec_htable_set</i>(3), <i>ec_htable_get</i>(3), <i>ec_htable_free</i>(3), <i>ec_htable_iter</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
