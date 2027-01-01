---
title: "qb_map_pref_iter_create(3)"
name: "qb_map_pref_iter_create"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_map_pref_iter_create/"
description: "qb_map_pref_iter_create – Create a prefix iterator."
---

<p>qb_map_pref_iter_create – Create a prefix iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbmap.h&gt;
qb_map_iter_t * qb_map_pref_iter_create(
    qb_map_t     *map,
    const char   *prefix
);</code></pre><h2>DESCRIPTION</h2>
<p>This will iterate over all items with the given prefix.</p> <h2>NOTE</h2>
<p>this is only supported by the trie.</p> <h2>SEE ALSO</h2>
<p><i>qb_trie_dump</i>(3), <i>qb_map_iter_create</i>(3), <i>qb_skiplist_create</i>(3), <i>qb_map_notify_del</i>(3), <i>qb_map_put</i>(3), <i>qb_map_count_get</i>(3), <i>qb_map_foreach</i>(3), <i>qb_map_iter_next</i>(3), <i>qb_map_get</i>(3), <i>qb_map_destroy</i>(3), <i>qb_hashtable_create</i>(3), <i>qb_map_iter_free</i>(3), <i>qb_map_notify_add</i>(3), <i>qb_trie_create</i>(3), <i>qb_map_notify_del_2</i>(3), <i>qb_map_rm</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
