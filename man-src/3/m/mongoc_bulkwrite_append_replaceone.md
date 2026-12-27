---
title: "mongoc_bulkwrite_append_replaceone(3)"
name: "mongoc_bulkwrite_append_replaceone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_append_replaceone/"
description: "mongoc_bulkwrite_append_replaceone – Adds a replace operation for the namespace ns."
---

<pre><code>bool
mongoc_bulkwrite_append_replaceone (mongoc_bulkwrite_t *self,
                                    const char *ns,
                                    const bson_t *filter,
                                    const bson_t *replacement,
                                    const mongoc_bulkwrite_replaceoneopts_t *opts /* May be NULL */,
                                    bson_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>Adds a replace operation for the namespace <b>ns</b>. Returns true on success. Returns false and sets <b>error</b> if an error occurred.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
