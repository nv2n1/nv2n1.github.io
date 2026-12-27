---
title: "mongoc_bulkwrite_execute(3)"
name: "mongoc_bulkwrite_execute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_execute/"
description: "mongoc_bulkwrite_execute – Executes a mongoc_bulkwrite_t."
---

<pre><code>mongoc_bulkwritereturn_t
mongoc_bulkwrite_execute (mongoc_bulkwrite_t *self, const mongoc_bulkwriteopts_t *opts);</code></pre><h2>DESCRIPTION</h2>
<p>Executes a mongoc_bulkwrite_t. Once executed, it is an error to call other functions on <b>self</b>, aside from mongoc_bulkwrite_check_acknowledged(), mongoc_bulkwrite_serverid(), and mongoc_bulkwrite_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
