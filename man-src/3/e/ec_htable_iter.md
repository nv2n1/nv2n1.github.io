---
title: "ec_htable_iter(3)"
name: "ec_htable_iter"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_htable_iter/"
description: "ec_htable_iter – Iterate the elements in the hash table."
---

<p>ec_htable_iter – Iterate the elements in the hash table.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/htable.h&gt;
struct ec_htable_elt_ref * ec_htable_iter(
    const struct ec_htable   *htable   /* The hash table. */
);</code></pre><h2>DESCRIPTION</h2>
<p>The typical usage is as below:</p>

<pre>for (iter = ec_htable_iter(htable);
     iter != NULL;
     iter = ec_htable_iter_next(iter)) {
   printf(&quot;  %s: %p0,
       ec_htable_iter_get_key(iter),
       ec_htable_iter_get_val(iter));
}</pre>
 <h2>RETURN VALUE</h2>
<p>An iterator element, or NULL if the htable is empty.</p> <h2>SEE ALSO</h2>
<p><i>ec_htable_iter_get_key</i>(3), <i>ec_htable_iter_get_val</i>(3), <i>ec_htable_iter_next</i>(3), <i>ec_htable_has_key</i>(3), <i>ec_htable_len</i>(3), <i>ec_htable</i>(3), <i>ec_htable_force_seed</i>(3), <i>ec_htable_dup</i>(3), <i>ec_htable_iter_get_key_len</i>(3), <i>ec_htable_dump</i>(3), <i>ec_htable_del</i>(3), <i>ec_htable_set</i>(3), <i>ec_htable_get</i>(3), <i>ec_htable_free</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
