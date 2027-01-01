---
title: "qb_map_get(3)"
name: "qb_map_get"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_map_get/"
description: "qb_map_get – Gets the value corresponding to the given key."
---

<p>qb_map_get – Gets the value corresponding to the given key.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbmap.h&gt;
void * qb_map_get(
    qb_map_t     *map,
    const char   *key
);</code></pre> <h2>RETURN VALUE</h2>
<p><b>NULL </b>(if the key does not exist)</p>
<p><b>a </b>pointer to the value</p> <h2>SEE ALSO</h2>
<p><i>qb_trie_dump</i>(3), <i>qb_map_iter_create</i>(3), <i>qb_skiplist_create</i>(3), <i>qb_map_notify_del</i>(3), <i>qb_map_put</i>(3), <i>qb_map_count_get</i>(3), <i>qb_map_foreach</i>(3), <i>qb_map_pref_iter_create</i>(3), <i>qb_map_iter_next</i>(3), <i>qb_map_destroy</i>(3), <i>qb_hashtable_create</i>(3), <i>qb_map_iter_free</i>(3), <i>qb_map_notify_add</i>(3), <i>qb_trie_create</i>(3), <i>qb_map_notify_del_2</i>(3), <i>qb_map_rm</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
