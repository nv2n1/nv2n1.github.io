---
title: "mongoc_bulkwrite_check_acknowledged(3)"
name: "mongoc_bulkwrite_check_acknowledged"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_check_acknowledged/"
description: "mongoc_bulkwrite_check_acknowledged – Checks whether or not the previous call to mongoc_bulkwrite_execute() used an acknowledged write concern."
---

<pre><code>mongoc_bulkwrite_check_acknowledged_t
mongoc_bulkwrite_check_acknowledged (const mongoc_bulkwrite_t * self, bson_error_t * error);</code></pre><h2>DESCRIPTION</h2>
<p>Checks whether or not the previous call to mongoc_bulkwrite_execute() used an acknowledged write concern. If an error occurred, the <b>is_ok</b> member of mongoc_bulkwrite_check_acknowledged_t will be <b>false</b> and <b>error</b> will be set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
