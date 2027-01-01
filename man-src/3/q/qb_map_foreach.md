---
title: "qb_map_foreach(3)"
name: "qb_map_foreach"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_map_foreach/"
description: "qb_map_foreach – Calls the given function for each of the key/value pairs in the map."
---

<p>qb_map_foreach – Calls the given function for each of the key/value pairs in the map.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbmap.h&gt;
void qb_map_foreach(
    qb_map_t             *map,
    qb_map_transverse_fn  func,
    void                 *user_data
);</code></pre><h2>DESCRIPTION</h2>
<p>The function is passed the key and value of each pair, and the given data parameter. The map is traversed in sorted order.</p> <h2>SEE ALSO</h2>
<p><i>qb_trie_dump</i>(3), <i>qb_map_iter_create</i>(3), <i>qb_skiplist_create</i>(3), <i>qb_map_notify_del</i>(3), <i>qb_map_put</i>(3), <i>qb_map_count_get</i>(3), <i>qb_map_pref_iter_create</i>(3), <i>qb_map_iter_next</i>(3), <i>qb_map_get</i>(3), <i>qb_map_destroy</i>(3), <i>qb_hashtable_create</i>(3), <i>qb_map_iter_free</i>(3), <i>qb_map_notify_add</i>(3), <i>qb_trie_create</i>(3), <i>qb_map_notify_del_2</i>(3), <i>qb_map_rm</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
