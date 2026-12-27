---
title: "mongoc_bulkwrite_append_insertone(3)"
name: "mongoc_bulkwrite_append_insertone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_append_insertone/"
description: "mongoc_bulkwrite_append_insertone – Adds a document to insert into the namespace ns."
---

<pre><code>bool
mongoc_bulkwrite_append_insertone (mongoc_bulkwrite_t *self,
                                   const char *ns,
                                   const bson_t *document,
                                   const mongoc_bulkwrite_insertoneopts_t *opts /* May be NULL */,
                                   bson_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>Adds a document to insert into the namespace <b>ns</b>. Returns true on success. Returns false and sets <b>error</b> if an error occurred.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
