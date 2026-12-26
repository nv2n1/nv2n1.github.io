---
title: "mongoc_client_get_collection(3)"
name: "mongoc_client_get_collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_collection/"
description: "mongoc_client_get_collection – Get a newly allocated mongoc_collection_t for the collection named collection in the database named db."
---

<pre><code>mongoc_collection_t *
mongoc_client_get_collection (mongoc_client_t *client,
                              const char *db,
                              const char *collection);</code></pre><p>Get a newly allocated mongoc_collection_t for the collection named collection in the database named db.</p><p>Tip:</p><p>Collections are automatically created on the MongoDB server upon insertion of the first document. There is no need to create a collection manually.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>db</b>: The name of the database containing the collection.</li> <li><b>collection</b>: The name of the collection.</li>
</ul><h2>RETURNS</h2>
<p>A newly allocated mongoc_collection_t that should be freed with mongoc_collection_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
