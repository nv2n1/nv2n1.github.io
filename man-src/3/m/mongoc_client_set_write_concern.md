---
title: "mongoc_client_set_write_concern(3)"
name: "mongoc_client_set_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_set_write_concern/"
description: "mongoc_client_set_write_concern – Sets the write concern for the client."
---

<pre><code>void
mongoc_client_set_write_concern (mongoc_client_t *client,
                                 const mongoc_write_concern_t *write_concern);</code></pre><p>Sets the write concern for the client. This only affects future operations, collections, and databases inheriting from client.</p><p>The default write concern is MONGOC_WRITE_CONCERN_W_DEFAULT: the driver blocks awaiting basic acknowledgement of write operations from MongoDB. This is the correct write concern for the great majority of applications.</p><p>It is a programming error to call this function on a client from a mongoc_client_pool_t. For pooled clients, set the write concern with the MongoDB URI instead.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>write_concern</b>: A mongoc_write_concern_t.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
