---
title: "qb_map_notify_add(3)"
name: "qb_map_notify_add"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_map_notify_add/"
description: "qb_map_notify_add – Add a notifier to the map."
---

<p>qb_map_notify_add – Add a notifier to the map.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbmap.h&gt;
int32_t qb_map_notify_add(
    qb_map_t         *m,          /* the map instance */
    /*
     * the key (or prefix) to attach the notification to.
     */
    const char       *key,
    qb_map_notify_fn  fn,         /* the callback */
    int32_t           events,     /* the type of events to register for. */
    void             *user_data   /* a pointer to be passed into the callback*/
);</code></pre><h2>PARAMS</h2>
<p><b>m </b><i>the map instance </i></p>
<p><b>key </b><i>the key (or prefix) to attach the notification to. </i></p>
<p><b>fn </b><i>the callback </i></p>
<p><b>events </b><i>the type of events to register for. </i></p>
<p><b>user_data </b><i>a pointer to be passed into the callback</i></p>  <h2>RETURN VALUE</h2>
<p><b>0 </b>success</p>
<p><b>-errno </b>failure</p> <h2>NOTE</h2>
<p>you can use key prefixes with trie maps.</p> <h2>SEE ALSO</h2>
<p><i>qb_trie_dump</i>(3), <i>qb_map_iter_create</i>(3), <i>qb_skiplist_create</i>(3), <i>qb_map_notify_del</i>(3), <i>qb_map_put</i>(3), <i>qb_map_count_get</i>(3), <i>qb_map_foreach</i>(3), <i>qb_map_pref_iter_create</i>(3), <i>qb_map_iter_next</i>(3), <i>qb_map_get</i>(3), <i>qb_map_destroy</i>(3), <i>qb_hashtable_create</i>(3), <i>qb_map_iter_free</i>(3), <i>qb_trie_create</i>(3), <i>qb_map_notify_del_2</i>(3), <i>qb_map_rm</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
