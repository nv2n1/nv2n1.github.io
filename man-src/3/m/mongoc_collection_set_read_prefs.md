---
title: "mongoc_collection_set_read_prefs(3)"
name: "mongoc_collection_set_read_prefs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_set_read_prefs/"
description: "mongoc_collection_set_read_prefs – Sets the default read preferences to use for operations on collection not specifying a read preference."
---

<pre><code>void
mongoc_collection_set_read_prefs (mongoc_collection_t *collection,
                                  const mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>read_prefs</b>: A mongoc_read_prefs_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the default read preferences to use for operations on <b>collection</b> not specifying a read preference.</p>
<p>The global default is MONGOC_READ_PRIMARY: if the client is connected to a replica set it reads from the primary, otherwise it reads from the current MongoDB server.</p>
<p>Please see the MongoDB website for a description of Read Preferences &lt;https://www.mongodb.com/docs/manual/core/read-preference/&gt;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
