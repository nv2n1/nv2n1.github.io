---
title: "qb_map_iter_free(3)"
name: "qb_map_iter_free"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_map_iter_free/"
description: "qb_map_iter_free – free the iterator"
---

<p>qb_map_iter_free – free the iterator</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbmap.h&gt;
void qb_map_iter_free(
    qb_map_iter_t   *i   /* the iterator */
);</code></pre><h2>PARAMS</h2>
<p><b>i </b><i>the iterator </i></p>  <h2>SEE ALSO</h2>
<p><i>qb_trie_dump</i>(3), <i>qb_map_iter_create</i>(3), <i>qb_skiplist_create</i>(3), <i>qb_map_notify_del</i>(3), <i>qb_map_put</i>(3), <i>qb_map_count_get</i>(3), <i>qb_map_foreach</i>(3), <i>qb_map_pref_iter_create</i>(3), <i>qb_map_iter_next</i>(3), <i>qb_map_get</i>(3), <i>qb_map_destroy</i>(3), <i>qb_hashtable_create</i>(3), <i>qb_map_notify_add</i>(3), <i>qb_trie_create</i>(3), <i>qb_map_notify_del_2</i>(3), <i>qb_map_rm</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
