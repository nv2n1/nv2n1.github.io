---
title: "mongoc_find_and_modify_opts_get_sort(3)"
name: "mongoc_find_and_modify_opts_get_sort"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_get_sort/"
description: "mongoc_find_and_modify_opts_get_sort – Copies the sort document set with mongoc_find_and_modify_opts_set_sort(), or initializes sort with an empty BSON document."
---

<pre><code>void
mongoc_find_and_modify_opts_get_sort (const mongoc_find_and_modify_opts_t *opts,
                                      bson_t *sort);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_find_and_modify_opts_t.</li> <li><b>sort</b>: An uninitialized <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>Copies the sort document set with mongoc_find_and_modify_opts_set_sort(), or initializes <b>sort</b> with an empty BSON document.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
