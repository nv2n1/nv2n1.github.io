---
title: "qb_hashtable_create(3)"
name: "qb_hashtable_create"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_hashtable_create/"
description: "qb_hashtable_create – Create an unsorted map based on a hashtable."
---

<p>qb_hashtable_create – Create an unsorted map based on a hashtable.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbmap.h&gt;
qb_map_t * qb_hashtable_create(
    size_t  max_size   /* maximum size of the hashtable*/
);</code></pre><h2>PARAMS</h2>
<p><b>max_size </b><i>maximum size of the hashtable</i></p>  <h2>RETURN VALUE</h2>
<p>the map instance</p> <h2>SEE ALSO</h2>
<p><i>qb_trie_dump</i>(3), <i>qb_map_iter_create</i>(3), <i>qb_skiplist_create</i>(3), <i>qb_map_notify_del</i>(3), <i>qb_map_put</i>(3), <i>qb_map_count_get</i>(3), <i>qb_map_foreach</i>(3), <i>qb_map_pref_iter_create</i>(3), <i>qb_map_iter_next</i>(3), <i>qb_map_get</i>(3), <i>qb_map_destroy</i>(3), <i>qb_map_iter_free</i>(3), <i>qb_map_notify_add</i>(3), <i>qb_trie_create</i>(3), <i>qb_map_notify_del_2</i>(3), <i>qb_map_rm</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
