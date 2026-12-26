---
title: "mongoc_database_get_collection(3)"
name: "mongoc_database_get_collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_get_collection/"
description: "mongoc_database_get_collection – Allocates a new mongoc_collection_t structure for the collection named name in database."
---

<pre><code>mongoc_collection_t *
mongoc_database_get_collection (mongoc_database_t *database,
                                const char *name);</code></pre><p>Allocates a new mongoc_collection_t structure for the collection named name in database.</p><h2>RETURNS</h2>
<p>A newly allocated mongoc_collection_t that should be freed with mongoc_collection_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
