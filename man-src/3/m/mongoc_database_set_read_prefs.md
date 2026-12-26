---
title: "mongoc_database_set_read_prefs(3)"
name: "mongoc_database_set_read_prefs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_set_read_prefs/"
description: "mongoc_database_set_read_prefs – This function sets the default read preferences to use on operations performed with database."
---

<pre><code>void
mongoc_database_set_read_prefs (mongoc_database_t *database,
                                const mongoc_read_prefs_t *read_prefs);</code></pre><p>This function sets the default read preferences to use on operations performed with database. Collections created with mongoc_database_get_collection() after this call will inherit these read preferences.</p><p>The global default is MONGOC_READ_PRIMARY: if the client is connected to a replica set it reads from the primary, otherwise it reads from the current MongoDB server.</p><p>Please see the MongoDB website for a description of Read Preferences &lt;https://www.mongodb.com/docs/manual/core/read-preference/&gt;.</p><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>read_prefs</b>: A mongoc_read_prefs_t.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
