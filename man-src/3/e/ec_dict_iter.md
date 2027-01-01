---
title: "ec_dict_iter(3)"
name: "ec_dict_iter"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_dict_iter/"
description: "ec_dict_iter – Iterate the elements in the hash table."
---

<p>ec_dict_iter – Iterate the elements in the hash table.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/dict.h&gt;
struct ec_dict_elt_ref * ec_dict_iter(
    const struct ec_dict   *dict   /* The hash table. */
);</code></pre><h2>DESCRIPTION</h2>
<p>The typical usage is as below:</p>

<pre>for (iter = ec_dict_iter(dict);
     iter != NULL;
     iter = ec_dict_iter_next(iter)) {
   printf(&quot;  %s: %p0,
       ec_dict_iter_get_key(iter),
       ec_dict_iter_get_val(iter));
}</pre>
 <h2>RETURN VALUE</h2>
<p>An iterator element, or NULL if the dict is empty.</p> <h2>SEE ALSO</h2>
<p><i>ec_dict_has_key</i>(3), <i>ec_dict_free</i>(3), <i>ec_dict_iter_get_val</i>(3), <i>ec_dict_len</i>(3), <i>ec_dict_dup</i>(3), <i>ec_dict_del</i>(3), <i>ec_dict</i>(3), <i>ec_dict_set</i>(3), <i>ec_dict_get</i>(3), <i>ec_dict_dump</i>(3), <i>ec_dict_iter_next</i>(3), <i>ec_dict_iter_get_key</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
