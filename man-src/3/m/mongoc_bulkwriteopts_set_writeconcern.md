---
title: "mongoc_bulkwriteopts_set_writeconcern(3)"
name: "mongoc_bulkwriteopts_set_writeconcern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteopts_set_writeconcern/"
description: "mongoc_bulkwriteopts_set_writeconcern – writeconcern is the write concern to use for this bulk write."
---

<pre><code>void
mongoc_bulkwriteopts_set_writeconcern (mongoc_bulkwriteopts_t *self, const mongoc_write_concern_t *writeconcern);</code></pre><h2>DESCRIPTION</h2>
<p><b>writeconcern</b> is the write concern to use for this bulk write. If a write concern is not set, defaults to the write concern set on the mongoc_client_t passed in mongoc_client_bulkwrite_new().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
