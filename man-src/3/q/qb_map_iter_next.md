---
title: "qb_map_iter_next(3)"
name: "qb_map_iter_next"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_map_iter_next/"
description: "qb_map_iter_next – Get the next item."
---

<p>qb_map_iter_next – Get the next item.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbmap.h&gt;
const char * qb_map_iter_next(
    qb_map_iter_t   *i,      /* the iterator */
    void           **value   /* (out) the next item's value*/
);</code></pre><h2>PARAMS</h2>
<p><b>i </b><i>the iterator </i></p>
<p><b>value </b><i>(out) the next item's value</i></p>  <h2>RETURN VALUE</h2>
<p><b>the </b>next key</p>
<p><b>NULL </b>- the end of the iteration</p> <h2>SEE ALSO</h2>
<p><i>qb_trie_dump</i>(3), <i>qb_map_iter_create</i>(3), <i>qb_skiplist_create</i>(3), <i>qb_map_notify_del</i>(3), <i>qb_map_put</i>(3), <i>qb_map_count_get</i>(3), <i>qb_map_foreach</i>(3), <i>qb_map_pref_iter_create</i>(3), <i>qb_map_get</i>(3), <i>qb_map_destroy</i>(3), <i>qb_hashtable_create</i>(3), <i>qb_map_iter_free</i>(3), <i>qb_map_notify_add</i>(3), <i>qb_trie_create</i>(3), <i>qb_map_notify_del_2</i>(3), <i>qb_map_rm</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
