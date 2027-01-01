---
title: "ec_dict_set(3)"
name: "ec_dict_set"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_dict_set/"
description: "ec_dict_set – Add/replace an object in the hash table."
---

<p>ec_dict_set – Add/replace an object in the hash table.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/dict.h&gt;
int ec_dict_set(
    struct ec_dict     *dict,     /* The hash table. */
    const char         *key,      /* The key string. Must not be NULL. */
    void               *val,      /* The pointer to be saved in the hash table. */
    /*
     * An optional pointer to a destructor function called when an object is
     * destroyed (ec_dict_del() or ec_dict_free()).
     */
    ec_dict_elt_free_t  free_cb
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error (errno is set). On error, the passed value is freed (free_cb(val) is called).</p> <h2>SEE ALSO</h2>
<p><i>ec_dict_iter</i>(3), <i>ec_dict_has_key</i>(3), <i>ec_dict_free</i>(3), <i>ec_dict_iter_get_val</i>(3), <i>ec_dict_len</i>(3), <i>ec_dict_dup</i>(3), <i>ec_dict_del</i>(3), <i>ec_dict</i>(3), <i>ec_dict_get</i>(3), <i>ec_dict_dump</i>(3), <i>ec_dict_iter_next</i>(3), <i>ec_dict_iter_get_key</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
