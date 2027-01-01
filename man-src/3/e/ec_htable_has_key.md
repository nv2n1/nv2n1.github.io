---
title: "ec_htable_has_key(3)"
name: "ec_htable_has_key"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_htable_has_key/"
description: "ec_htable_has_key – Check if the hash table contains this key."
---

<p>ec_htable_has_key – Check if the hash table contains this key.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/htable.h&gt;
bool ec_htable_has_key(
    const struct ec_htable   *htable,   /* The hash table. */
    const void               *key,      /* The key. */
    size_t                    key_len   /* The key length. */
);</code></pre><h2>RETURN VALUE</h2>
<p>true if it contains the key, else false.</p> <h2>SEE ALSO</h2>
<p><i>ec_htable_iter_get_key</i>(3), <i>ec_htable_iter_get_val</i>(3), <i>ec_htable_iter_next</i>(3), <i>ec_htable_len</i>(3), <i>ec_htable</i>(3), <i>ec_htable_force_seed</i>(3), <i>ec_htable_dup</i>(3), <i>ec_htable_iter_get_key_len</i>(3), <i>ec_htable_dump</i>(3), <i>ec_htable_del</i>(3), <i>ec_htable_set</i>(3), <i>ec_htable_get</i>(3), <i>ec_htable_free</i>(3), <i>ec_htable_iter</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
