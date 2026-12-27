---
title: "mongoc_find_and_modify_opts_get_update(3)"
name: "mongoc_find_and_modify_opts_get_update"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_get_update/"
description: "mongoc_find_and_modify_opts_get_update – Copies the update document set with mongoc_find_and_modify_opts_set_update(), or initializes update with an empty BSON document."
---

<pre><code>void
mongoc_find_and_modify_opts_get_update (
   const mongoc_find_and_modify_opts_t *opts, bson_t *update);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_find_and_modify_opts_t.</li> <li><b>update</b>: An uninitialized <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>Copies the update document set with mongoc_find_and_modify_opts_set_update(), or initializes <b>update</b> with an empty BSON document.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
