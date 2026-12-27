---
title: "mongoc_bulkwrite_new(3)"
name: "mongoc_bulkwrite_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_new/"
description: "mongoc_bulkwrite_new – Returns a new mongoc_bulkwrite_t."
---

<pre><code>mongoc_bulkwrite_t *
mongoc_bulkwrite_new (void);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a new mongoc_bulkwrite_t. Free with mongoc_bulkwrite_destroy().</p>
<p>A client must be assigned with mongoc_bulkwrite_set_client() prior to execution.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
