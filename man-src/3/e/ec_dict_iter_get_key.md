---
title: "ec_dict_iter_get_key(3)"
name: "ec_dict_iter_get_key"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_dict_iter_get_key/"
description: "ec_dict_iter_get_key – Get a pointer to the key of the current element."
---

<p>ec_dict_iter_get_key – Get a pointer to the key of the current element.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/dict.h&gt;
const char * ec_dict_iter_get_key(
    const struct ec_dict_elt_ref   *iter   /* The hash table iterator. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The current element key, or NULL if the iterator points to an invalid element.</p> <h2>SEE ALSO</h2>
<p><i>ec_dict_iter</i>(3), <i>ec_dict_has_key</i>(3), <i>ec_dict_free</i>(3), <i>ec_dict_iter_get_val</i>(3), <i>ec_dict_len</i>(3), <i>ec_dict_dup</i>(3), <i>ec_dict_del</i>(3), <i>ec_dict</i>(3), <i>ec_dict_set</i>(3), <i>ec_dict_get</i>(3), <i>ec_dict_dump</i>(3), <i>ec_dict_iter_next</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
