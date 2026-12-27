---
title: "mongoc_bulkwriteopts_set_ordered(3)"
name: "mongoc_bulkwriteopts_set_ordered"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteopts_set_ordered/"
description: "mongoc_bulkwriteopts_set_ordered – ordered specifies whether the operations in this bulk write should be executed in the order in which they were specified."
---

<pre><code>void
mongoc_bulkwriteopts_set_ordered (mongoc_bulkwriteopts_t *self, bool ordered);</code></pre><h2>DESCRIPTION</h2>
<p><b>ordered</b> specifies whether the operations in this bulk write should be executed in the order in which they were specified. If false, writes will continue to be executed if an individual write fails. If true, writes will stop executing if an individual write fails.</p>
<p>By default, bulk writes are ordered.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
