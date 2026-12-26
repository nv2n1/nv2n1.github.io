---
title: "mongoc_client_get_database(3)"
name: "mongoc_client_get_database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_database/"
description: "mongoc_client_get_database – Get a newly allocated mongoc_database_t for the database named name."
---

<pre><code>mongoc_database_t *
mongoc_client_get_database (mongoc_client_t *client,
                            const char *name);</code></pre><p>Get a newly allocated mongoc_database_t for the database named name.</p><p>Tip:</p><p>Databases are automatically created on the MongoDB server upon insertion of the first document into a collection. There is no need to create a database manually.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>name</b>: The name of the database.</li>
</ul><h2>RETURNS</h2>
<p>A newly allocated mongoc_database_t that should be freed with mongoc_database_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
