---
title: "mongoc_client_set_read_prefs(3)"
name: "mongoc_client_set_read_prefs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_set_read_prefs/"
description: "mongoc_client_set_read_prefs – Sets the default read preferences to use with future operations upon client."
---

<pre><code>void
mongoc_client_set_read_prefs (mongoc_client_t *client,
                              const mongoc_read_prefs_t *read_prefs);</code></pre><p>Sets the default read preferences to use with future operations upon client.</p><p>The global default is to read from the replica set primary.</p><p>It is a programming error to call this function on a client from a mongoc_client_pool_t. For pooled clients, set the read preferences with the MongoDB URI instead.</p><p>Please see the MongoDB website for a description of Read Preferences &lt;https://www.mongodb.com/docs/manual/core/read-preference/&gt;.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>read_prefs</b>: A mongoc_read_prefs_t.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
