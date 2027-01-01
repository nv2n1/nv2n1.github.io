---
title: "ec_dict_dump(3)"
name: "ec_dict_dump"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_dict_dump/"
description: "ec_dict_dump – Dump a hash table."
---

<p>ec_dict_dump – Dump a hash table.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/dict.h&gt;
void ec_dict_dump(
    FILE                   *out,   /* The stream where the dump is sent. */
    const struct ec_dict   *dict   /* The hash table. */
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_dict_iter</i>(3), <i>ec_dict_has_key</i>(3), <i>ec_dict_free</i>(3), <i>ec_dict_iter_get_val</i>(3), <i>ec_dict_len</i>(3), <i>ec_dict_dup</i>(3), <i>ec_dict_del</i>(3), <i>ec_dict</i>(3), <i>ec_dict_set</i>(3), <i>ec_dict_get</i>(3), <i>ec_dict_iter_next</i>(3), <i>ec_dict_iter_get_key</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
