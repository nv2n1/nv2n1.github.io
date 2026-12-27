---
title: "mongoc_bulkwrite_replaceoneopts_set_sort(3)"
name: "mongoc_bulkwrite_replaceoneopts_set_sort"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_replaceoneopts_set_sort/"
description: "mongoc_bulkwrite_replaceoneopts_set_sort – sort specifies a sorting order if the query matches multiple documents."
---

<pre><code>void
mongoc_bulkwrite_replaceoneopts_set_sort (mongoc_bulkwrite_replaceoneopts_t *self, bson_t* sort);</code></pre><h2>DESCRIPTION</h2>
<p><b>sort</b> specifies a sorting order if the query matches multiple documents. The first document matched by the sort order will be replaced. This option is only sent if the caller explicitly provides a value.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
