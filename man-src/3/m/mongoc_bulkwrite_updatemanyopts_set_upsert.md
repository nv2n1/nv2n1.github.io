---
title: "mongoc_bulkwrite_updatemanyopts_set_upsert(3)"
name: "mongoc_bulkwrite_updatemanyopts_set_upsert"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_updatemanyopts_set_upsert/"
description: "mongoc_bulkwrite_updatemanyopts_set_upsert – If upsert is true, creates a new document if no document matches the query."
---

<pre><code>void
mongoc_bulkwrite_updatemanyopts_set_upsert (mongoc_bulkwrite_updatemanyopts_t *self, bool upsert);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>upsert</b> is true, creates a new document if no document matches the query.</p>
<p>The <b>upsert</b> option is not sent if this function is not called. The server's default value is false.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
