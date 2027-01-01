---
title: "ec_dict_has_key(3)"
name: "ec_dict_has_key"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_dict_has_key/"
description: "ec_dict_has_key – Check if the hash table contains this key."
---

<p>ec_dict_has_key – Check if the hash table contains this key.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/dict.h&gt;
bool ec_dict_has_key(
    const struct ec_dict   *dict,  /* The hash table. */
    const char             *key    /* The key string. Must not be NULL. */
);</code></pre><h2>RETURN VALUE</h2>
<p>true if it contains the key, false otherwise. If key is NULL, false is returned and errno is set to EINVAL.</p> <h2>SEE ALSO</h2>
<p><i>ec_dict_iter</i>(3), <i>ec_dict_free</i>(3), <i>ec_dict_iter_get_val</i>(3), <i>ec_dict_len</i>(3), <i>ec_dict_dup</i>(3), <i>ec_dict_del</i>(3), <i>ec_dict</i>(3), <i>ec_dict_set</i>(3), <i>ec_dict_get</i>(3), <i>ec_dict_dump</i>(3), <i>ec_dict_iter_next</i>(3), <i>ec_dict_iter_get_key</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
