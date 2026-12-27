---
title: "mongoc_bulkwrite_append_updateone(3)"
name: "mongoc_bulkwrite_append_updateone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_append_updateone/"
description: "mongoc_bulkwrite_append_updateone – Adds a single-document update for the namespace ns."
---

<pre><code>bool
mongoc_bulkwrite_append_updateone (mongoc_bulkwrite_t *self,
                                   const char *ns,
                                   const bson_t *filter,
                                   const bson_t *update,
                                   const mongoc_bulkwrite_updateoneopts_t *opts /* May be NULL */,
                                   bson_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>Adds a single-document update for the namespace <b>ns</b>. Returns true on success. Returns false and sets <b>error</b> if an error occurred.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
