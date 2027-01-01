---
title: "ec_htable_del(3)"
name: "ec_htable_del"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_htable_del/"
description: "ec_htable_del – Delete an object from the hash table."
---

<p>ec_htable_del – Delete an object from the hash table.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/htable.h&gt;
int ec_htable_del(
    struct ec_htable   *htable,   /* The hash table. */
    const void         *key,      /* The key. */
    size_t              key_len   /* The key length. */
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_htable_iter_get_key</i>(3), <i>ec_htable_iter_get_val</i>(3), <i>ec_htable_iter_next</i>(3), <i>ec_htable_has_key</i>(3), <i>ec_htable_len</i>(3), <i>ec_htable</i>(3), <i>ec_htable_force_seed</i>(3), <i>ec_htable_dup</i>(3), <i>ec_htable_iter_get_key_len</i>(3), <i>ec_htable_dump</i>(3), <i>ec_htable_set</i>(3), <i>ec_htable_get</i>(3), <i>ec_htable_free</i>(3), <i>ec_htable_iter</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
