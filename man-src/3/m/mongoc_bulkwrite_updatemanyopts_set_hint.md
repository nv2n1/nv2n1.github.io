---
title: "mongoc_bulkwrite_updatemanyopts_set_hint(3)"
name: "mongoc_bulkwrite_updatemanyopts_set_hint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_updatemanyopts_set_hint/"
description: "mongoc_bulkwrite_updatemanyopts_set_hint – Specifies the index to use."
---

<pre><code>void
mongoc_bulkwrite_updatemanyopts_set_hint (mongoc_bulkwrite_updatemanyopts_t *self, const bson_value_t *hint);</code></pre><h2>DESCRIPTION</h2>
<p>Specifies the index to use. Specify either the index name as a string or the index key pattern. If specified, then the query system will only consider plans using the hinted index.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
