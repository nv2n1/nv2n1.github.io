---
title: "ec_htable_set(3)"
name: "ec_htable_set"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_htable_set/"
description: "ec_htable_set – Add/replace an object in the hash table."
---

<p>ec_htable_set – Add/replace an object in the hash table.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/htable.h&gt;
int ec_htable_set(
    struct ec_htable     *htable,   /* The hash table. */
    const void           *key,      /* The key. */
    size_t                key_len,  /* The key length. */
    void                 *val,      /* The pointer to be saved in the hash table. */
    /*
     * An optional pointer to a destructor function called when an object is
     * destroyed (ec_htable_del() or ec_htable_free()).
     */
    ec_htable_elt_free_t  free_cb
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error (errno is set). On error, the passed value is freed (free_cb(val) is called).</p> <h2>SEE ALSO</h2>
<p><i>ec_htable_iter_get_key</i>(3), <i>ec_htable_iter_get_val</i>(3), <i>ec_htable_iter_next</i>(3), <i>ec_htable_has_key</i>(3), <i>ec_htable_len</i>(3), <i>ec_htable</i>(3), <i>ec_htable_force_seed</i>(3), <i>ec_htable_dup</i>(3), <i>ec_htable_iter_get_key_len</i>(3), <i>ec_htable_dump</i>(3), <i>ec_htable_del</i>(3), <i>ec_htable_get</i>(3), <i>ec_htable_free</i>(3), <i>ec_htable_iter</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
