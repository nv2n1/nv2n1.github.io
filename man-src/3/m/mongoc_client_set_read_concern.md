---
title: "mongoc_client_set_read_concern(3)"
name: "mongoc_client_set_read_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_set_read_concern/"
description: "mongoc_client_set_read_concern – Sets the read concern for the client."
---

<pre><code>void
mongoc_client_set_read_concern (mongoc_client_t *client,
                                const mongoc_read_concern_t *read_concern);</code></pre><p>Sets the read concern for the client. This only affects future operations, collections, and databases inheriting from client.</p><p>The default read concern is MONGOC_READ_CONCERN_LEVEL_LOCAL. This is the correct read concern for the great majority of applications.</p><p>It is a programming error to call this function on a client from a mongoc_client_pool_t. For pooled clients, set the read concern with the MongoDB URI instead.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>read_concern</b>: A mongoc_read_concern_t.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
