---
title: "qb_map_put(3)"
name: "qb_map_put"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_map_put/"
description: "qb_map_put – Inserts a new key and value into a qb_map_t."
---

<p>qb_map_put – Inserts a new key and value into a qb_map_t.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbmap.h&gt;
void qb_map_put(
    qb_map_t     *map,
    const char   *key,
    const void   *value
);</code></pre><h2>DESCRIPTION</h2>
<p>If the key already exists in the qb_map_t, it gets replaced by the new key.</p> <h2>SEE ALSO</h2>
<p><i>qb_trie_dump</i>(3), <i>qb_map_iter_create</i>(3), <i>qb_skiplist_create</i>(3), <i>qb_map_notify_del</i>(3), <i>qb_map_count_get</i>(3), <i>qb_map_foreach</i>(3), <i>qb_map_pref_iter_create</i>(3), <i>qb_map_iter_next</i>(3), <i>qb_map_get</i>(3), <i>qb_map_destroy</i>(3), <i>qb_hashtable_create</i>(3), <i>qb_map_iter_free</i>(3), <i>qb_map_notify_add</i>(3), <i>qb_trie_create</i>(3), <i>qb_map_notify_del_2</i>(3), <i>qb_map_rm</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
